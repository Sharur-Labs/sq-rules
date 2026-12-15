"""Run the v0.2 CLI against source fixtures. Never execute the fixtures."""

import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SQ = sys.argv.pop(1) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "sq"
LANGUAGES = {
    "c": "c", "cpp": "cpp", "cs": "csharp", "go": "go", "java": "java",
    "js": "javascript", "py": "python", "rb": "ruby", "rs": "rust",
    "ts": "typescript", "tsx": "tsx",
}


class Rules(unittest.TestCase):
    def query(self, *statements, truncated=False):
        args = [SQ, str(ROOT), "--strict", "--status-json"]
        for statement in statements:
            args.extend(["-q", statement])
        result = subprocess.run(args, text=True, capture_output=True)
        self.assertEqual(result.returncode, int(truncated), result.stderr or result.stdout)
        coverage, *records = map(json.loads, result.stdout.splitlines())
        self.assertTrue(coverage["complete"], coverage)
        self.assertEqual(len(records), len(statements))
        for record in records:
            self.assertEqual(record["status"], "truncated" if truncated else "ok", record)
            for label in record.get("labels", []):
                self.assertLessEqual(len(label["message"]), 120, label["rule"])
        return records

    def test_api_labels(self):
        # Let the native parser validate grammar. Read just the naming and
        # exact-callee conventions used by the API files for coverage checks.
        ids = set()
        by_callee = {}
        for path in (ROOT / "rules").glob("*.sq"):
            text = path.read_text(encoding="utf-8")
            names = re.findall(r"^RULE '([^']+)'", text, re.M)
            self.assertTrue(names, path)
            for name in names:
                self.assertTrue(name.startswith(path.stem + "-"), name)
                self.assertNotIn(name, ids)
                ids.add(name)
            if path.stem == "flow":
                continue
            callees = re.findall(r"WHEN CALLEE = '([^']+)'", text)
            self.assertEqual(len(names), len(callees), path)
            for callee, name in zip(callees, names):
                self.assertNotIn(callee, by_callee)
                by_callee[callee] = name

        handoffs = {}
        no_args = {}
        covered = set()
        for path in (ROOT / "tests/fixtures").glob("*.*"):
            lang = LANGUAGES[path.suffix[1:]]
            for number, line in enumerate(path.read_text().splitlines(), 1):
                # Each positive fixture line starts with a single API call.
                callee, _, arguments = line.strip().partition("(")
                if callee in by_callee:
                    name = by_callee[callee]
                    self.assertIn(name.split("-")[0], (lang, "serialization"), line)
                    covered.add(lang)
                    calls = no_args if arguments.startswith(")") else handoffs
                    calls[path.relative_to(ROOT).as_posix(), number] = name
        self.assertEqual(covered, set(LANGUAGES.values()))
        self.assertEqual(set(handoffs.values()) | set(no_args.values()), set(by_callee.values()))
        trace, locate, sites = self.query(
            "TRACE PARAMETER 'value'", "LOCATE ':value'", "CALLS FROM 'noArguments'"
        )
        # The only unlabeled handoff in each fixture should be unrelated(value).
        self.assertEqual(trace["rows"], len(handoffs) + len(LANGUAGES))
        self.assertEqual(sites["rows"], len(no_args))
        for record, expected in ((trace, handoffs), (locate, handoffs), (sites, no_args)):
            labels = record["labels"]
            actual = {(label["path"], label["line"]): label["rule"] for label in labels}
            self.assertEqual(len(labels), len(actual), "duplicate labels at a call site")
            self.assertDictEqual(actual, expected)

        # Check every spelling independently of argument tracking. Keep each
        # invocation under the engine's 256-statement limit.
        callees = sorted(by_callee)
        for start in range(0, len(callees), 128):
            batch = callees[start:start + 128]
            records = self.query(*(f"CALLS TO '{callee}'" for callee in batch))
            for callee, result in zip(batch, records):
                with self.subTest(callee=callee):
                    self.assertGreater(result["rows"], 0)
                    self.assertEqual(
                        [label["rule"] for label in result["labels"]],
                        [by_callee[callee]] * result["rows"],
                    )

    def test_call_sites(self):
        calls, negative, prop, raw = self.query(
            "CALLS TO 'pickle.loads'", "CALLS TO 'unrelated'",
            "CALLS FROM 'propOnly'", "SELECT 'pickle.loads' AS callee",
        )
        self.assertEqual(calls["rows"], 2)
        self.assertEqual(len(calls["labels"]), 2)
        for label in calls["labels"]:
            self.assertEqual(label["rule"], "python-pickle-loads")
            self.assertIn("Insecure deserialization risk", label["message"])
        self.assertEqual(negative["rows"], len(LANGUAGES))
        for result in (negative, prop, raw):
            self.assertFalse(result.get("labels"))

    def test_forwarding(self):
        trace = "TRACE PARAMETER 'data' IN 'ingest'"
        full, filtered, other = self.query(
            trace, trace + " TO 'pickle.loads'", trace + " TO 'restore'"
        )
        for result, row in ((full, 2), (filtered, 1)):
            self.assertEqual(result["rows"], row)
            self.assertEqual(
                [(label["row"], label["path"], label["line"], label["rule"])
                 for label in result["labels"]],
                [(row, "tests/flows/reader.py", 5, "python-pickle-loads")],
            )
        self.assertEqual(other["rows"], 1)
        self.assertFalse(other.get("labels"))
        lifecycle, = self.query("LIFECYCLE FROM 'tests/flows/entry.py' LINE 4 COLUMN 12")
        self.assertEqual(lifecycle["rows"], 5)
        self.assertFalse(lifecycle.get("labels"))

    def test_only_the_selected_parameter_is_traced(self):
        control, stream, calls = self.query(
            "TRACE PARAMETER 'control' IN 'separate'",
            "TRACE PARAMETER 'stream' IN 'separate'",
            "CALLS FROM 'separate'",
        )
        self.assertEqual(control["rows"], 1)
        self.assertFalse(control.get("labels"))
        for result in (stream, calls):
            self.assertEqual([label["rule"] for label in result["labels"]], ["python-pickle-load"])

    def test_deserialization_messages(self):
        for callee, phrase in (
            ("pickle.load", "Insecure deserialization risk"),
            ("yaml.unsafe_load", "Insecure deserialization risk"),
            ("Marshal.load", "Insecure deserialization risk"),
            ("yaml.load", "loader"),
            ("yaml.loads", "helper"),
        ):
            with self.subTest(callee=callee):
                result, = self.query(f"TRACE PARAMETER 'value' IN 'decode' TO '{callee}'")
                self.assertTrue(result["labels"])
                for label in result["labels"]:
                    self.assertIn(phrase, label["message"])
        ordinary, = self.query("CALLS TO 'JSON.parse'")
        for label in ordinary["labels"]:
            self.assertNotIn("insecure deserialization", label["message"].lower())

    def test_rendering_messages(self):
        helpers, insertion, prop = self.query(
            "TRACE PARAMETER 'value' IN 'render' FILE 'tests/fixtures/sample.tsx'",
            "TRACE PARAMETER 'value' IN 'insert' FILE 'tests/fixtures/sample.tsx'",
            "TRACE PARAMETER 'markup' IN 'propOnly'",
        )
        for result in (helpers, insertion):
            messages = [label["message"] for label in result["labels"]]
            self.assertEqual(sum("HTML injection risk" in msg for msg in messages), 3)
        self.assertFalse(prop.get("labels"))

    def test_native_contracts(self):
        for callee, phrase in (
            ("strcpy", "Buffer overflow risk"),
            ("std::strcpy", "Buffer overflow risk"),
            ("strncpy", "Missing null terminator risk"),
            ("std::strncpy", "Missing null terminator risk"),
            ("malloc", "Uninitialized memory"),
        ):
            with self.subTest(callee=callee):
                result, = self.query(f"TRACE PARAMETER 'value' TO '{callee}'")
                self.assertEqual(result["rows"], 1)
                self.assertIn(phrase, result["labels"][0]["message"])
        slices, = self.query("TRACE PARAMETER 'value' IN 'slices'")
        self.assertEqual([label["rule"] for label in slices["labels"]], [
            "rust-slice-from-raw-parts", "rust-slice-from-raw-parts-mut"
        ])

    def test_consequences_are_visible(self):
        # Pin the important consequence without fixing the entire sentence.
        warnings = {
            "pthread_cond_wait": "spurious wakeups",
            "std::atomic_wait": "block indefinitely",
            "File.OpenWrite": "old bytes",
            "signal.Notify": "drops notifications",
            "Executors.newFixedThreadPool": "exhaust memory",
            "fs.createWriteStream": "empties an existing file",
            "os.write": "fewer bytes",
            "File.read": "exhaust memory",
            "std::thread::JoinHandle::join": "deadlock",
            "Deno.openSync": "empties an existing file",
            "localStorage.clear": "data loss",
            "navigator.clipboard.read": "privacy risk",
        }
        results = self.query(*(f"CALLS TO '{callee}'" for callee in warnings))
        for (callee, phrase), record in zip(warnings.items(), results):
            with self.subTest(callee=callee):
                self.assertTrue(record.get("labels"))
                for label in record["labels"]:
                    self.assertIn(phrase, label["message"].lower())

    def test_human_trace_displays_full_warnings(self):
        for statement in ("TRACE PARAMETER 'value'", "CALLS FROM 'noArguments'"):
            with self.subTest(statement=statement):
                self.check_displayed_warnings(statement)

    def check_displayed_warnings(self, statement):
        record, = self.query(statement)
        output = subprocess.check_output(
            [SQ, str(ROOT), "--strict", "-q", statement], text=True
        )
        shown = re.findall(r"label \[([^\]]+)\] (.+)$", output, re.M)
        expected = [(label["rule"], label["message"]) for label in record["labels"]]
        self.assertCountEqual(shown, expected)

    def test_flow_labels(self):
        source = "LIFECYCLE FROM 'tests/flows/flow.py' LINE {} COLUMN {}"
        caller = source.format(5, 12)
        branch = "TRACE PARAMETER 'record' IN 'branch'"
        results = self.query(
            "TRACE PARAMETER 'item'", caller, source.format(9, 11),
            source.format(13, 14), source.format(25, 14),
            branch, branch + " TO 'restore'",
        )
        results += self.query(caller + " DEPTH 1", truncated=True)
        expected = [
            ["flow-cycle", "flow-unmapped", "flow-ambiguous"],
            ["flow-unused-result"], ["flow-call-cycle"], ["flow-unmapped"],
            ["flow-ambiguous"], ["flow-cross-file-branch", "python-pickle-loads"],
            [], ["flow-depth-limit"],
        ]
        actual = [[label["rule"] for label in r.get("labels", [])] for r in results]
        self.assertEqual(actual, expected)
        names = re.findall(r"^RULE '([^']+)'", (ROOT / "rules/flow.sq").read_text(), re.M)
        covered = {name for group in actual for name in group if name.startswith("flow-")}
        self.assertEqual(set(names), covered)


if __name__ == "__main__":
    unittest.main()
