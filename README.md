# sq-rules

The default ruleset for [Sharur Sourcequery v0.2](https://github.com/Sharur-Labs/sharur-sourcequery/pull/59)
contains **503 rules across 11 languages**. It adds warnings to query results
so developers can see what a call does, when it poses a risk, and what to
check at the call site.

- **496 API rules** cover memory ownership, data loss, blocking calls, privacy,
  deserialization, and other documented API hazards.
- **7 parameter flow rules** highlight cross-file branches, ambiguous targets,
  unmapped arguments, cycles, unused return values, and lifecycle depth limits.

[Install the rules](#use-in-another-project) · [Browse coverage](#coverage) · [Run the tests](#test-and-extend)

## Try it

Run these commands from this checkout using the v0.2 `sq` binary.

```sh
sq . --strict -q "TRACE PARAMETER 'data' IN 'ingest'"
sq . --strict -q "LIFECYCLE FROM 'tests/flows/flow.py' LINE 5 COLUMN 12"
sq . --strict -q "CALLS FROM 'noArguments' FILE 'tests/fixtures/sample.tsx'"
```

In the first example, `ingest` assigns its parameter to an alias and passes it
to `restore` in [another file](tests/flows/reader.py). The second hop calls
`pickle.loads`. The label names the **insecure deserialization risk** and
explains why the trustworthiness of the bytes matters. The second example
shows `flow-unused-result` where the caller discards a return value. The
third shows warnings about clearing browser storage and reading the system
clipboard. These calls have no arguments, so they appear in call queries
without producing a parameter handoff.

## Use in another project

Copy the contents of [rules/](rules/) under the directory you index. From
this checkout, substitute your project directory for the example path.

```sh
project=/path/to/project
mkdir -p "$project/sq-rules"
cp rules/*.sq "$project/sq-rules/"
sq "$project" --strict -q "OVERVIEW SUMMARY"
```

Sourcequery discovers regular `.sq` files at index time. Use `.reload` in an
open shell after editing them. Keep one copy of each rule under the indexed
directory. Symlinks and excluded directories such as `build`, `dist`, and
`node_modules` are skipped.

Add `--status-json` for JSON Lines output. Each matching query record includes
a `labels` array with the result row, file, line, byte column, rule ID, and
message. A label does not change the query exit code. Use `--strict` to
surface incomplete coverage, including malformed rule files.

## Coverage

| File | Rules | Examples of what the labels explain | Example reference |
| --- | ---: | --- | --- |
| [C](rules/c.sq) | 62 | String bounds, memory allocation, file writes and thread synchronization | [POSIX memory allocation](https://pubs.opengroup.org/onlinepubs/9799919799/functions/malloc.html) |
| [C++](rules/cpp.sq) | 59 | String termination, iterator ranges, storage lifetime and atomic waits | [Object lifetime](https://eel.is/c++draft/basic.life) |
| [C#](rules/csharp.sq) | 46 | Unmanaged memory, file replacement, lock contention and task deadlocks | [GCHandle.Alloc](https://learn.microsoft.com/en-us/dotnet/api/system.runtime.interopservices.gchandle.alloc) |
| [Go](rules/go.sq) | 45 | Pointer lifetime, buffered writes, missed signals and abrupt exits | [unsafe](https://pkg.go.dev/unsafe) |
| [Java](rules/java.sq) | 41 | Object streams, direct buffers, unbounded queues and JVM settings | [Files](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html) |
| [JavaScript](rules/javascript.sq) | 35 | Node.js buffers, synchronous and asynchronous file operations, document writes | [Node.js Buffer](https://nodejs.org/api/buffer.html#what-makes-bufferallocunsafe-and-bufferallocunsafeslow-unsafe) |
| [Python](rules/python.sq) | 52 | Pickle, YAML loaders, native buffers, filesystem and process changes | [pickle](https://docs.python.org/3/library/pickle.html) |
| [Ruby](rules/ruby.sq) | 40 | Marshal and Psych, native allocations, descriptor ownership | [Marshal](https://docs.ruby-lang.org/en/master/Marshal.html) |
| [Rust](rules/rust.sq) | 51 | Raw pointer ownership, allocator contracts, buffered writes and blocking calls | [Box::from_raw](https://doc.rust-lang.org/std/boxed/struct.Box.html#method.from_raw) |
| [TypeScript](rules/typescript.sq) | 31 | Deno filesystem calls, permissions and native libraries | [Deno.open](https://docs.deno.com/api/deno/~/Deno.open) |
| [TSX](rules/tsx.sq) | 31 | Markup rendering, browser storage, clipboard, device and location access | [Media devices](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia) |
| [Shared parsers](rules/serialization.sq) | 3 | Spellings shared across runtimes, including `yaml.load` and `JSON.parse` | [YAML.parse](https://eemeli.org/yaml/#yaml-parse) |
| [Parameter flow](rules/flow.sq) | 7 | Cross-file branches, ambiguous targets, unmapped arguments, recursion, unused results and depth limits | [Lifecycle](https://github.com/Sharur-Labs/sharur-sourcequery/blob/df7bf0ea7a3aa66f712eb3325c9f4143c4bf40a9/docs/lifecycle.md) |

## Interpret a warning

- **Call names are exact and case-sensitive.** A file groups rules by ecosystem.
  v0.2 has no language, receiver-type, argument-position or import-identity
  predicate. A rule for `os.remove` also matches a local object written that
  way. It misses `remove` imported directly. Browser and Node.js rules work
  across JavaScript, TypeScript and TSX when the spelling matches.
- **The query determines what gets labeled.** `CALLS TO` and `CALLS FROM`
  show call sites. `TRACE` labels a handoff only when the selected parameter
  or a tracked alias reaches an argument. A `TO` filter can hide earlier
  hops and change the visible fanout. `LOCATE ':value'` can label argument
  uses. Lifecycle rows expose status and hop information but no callee.
- **Check the condition in the message.** The engine cannot establish input
  trust, sanitization, loader configuration, or which overload ran. For
  example, [pickle](https://docs.python.org/3/library/pickle.html) can run
  code when restoring an object. The loader determines how
  [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation) constructs objects.
  `yaml.loads` covers a possible wrapper spelling. PyYAML provides `yaml.load`.
- **JSX attributes are outside the call grammar.** The two helper spellings
  `dangerouslySetInnerHTML(...)` and `dangerouslySetInnerHtml(...)` match
  literal calls. React's [`dangerouslySetInnerHTML` prop](https://react.dev/reference/react-dom/components/common#dangerously-setting-the-inner-html)
  produces no call row. [Raw HTML insertion](https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML)
  can expose users to cross-site scripting if the markup is untrusted.

## Test and extend

Use Python 3 and a native v0.2 build. The fixtures are **parse-only**.
They contain illustrative calls with side effects and deliberately incomplete
programs. The test runner passes them to the indexer without executing them.

```sh
python3 tests/check.py /path/to/sourcequery
```

The 10 integration tests check every spelling with `CALLS TO` and verify
fixture paths and lines with `TRACE` and `LOCATE` for parameter handoffs or
`CALLS FROM` for calls without arguments. They compare terminal output to JSON
to catch clipped warnings and check cross-file forwarding, filtering,
lifecycle stops, message wording, unrelated calls, and raw SQL.

For an API addition, confirm the spelling with `CALLS FROM` and use a unique,
stable ID prefixed with the rule file stem. Keep one declaration per spelling.
Name the consequence and when it applies. For example, say which open modes
discard existing data instead of warning about every file open. Keep messages
within 120 characters so the CLI shows the entire warning. Update the counts
above when adding or removing rules.

The allocation warning in [rules/c.sq](rules/c.sq) illustrates the format.

```sql
RULE 'c-malloc'
  WHEN CALLEE = 'malloc'
  EMIT 'Uninitialized memory allocation. Check for a null return and initialize the storage before reading it.';
```

Add a standalone call to the corresponding [fixture](tests/fixtures/) with a
parameter named `value` passed directly once. For an API with no arguments,
put the call in the fixture's `noArguments` function. For a flow rule, add a focused
case to [tests/flows/](tests/flows/) and assert the result in [tests/check.py](tests/check.py).
The [rules PR](https://github.com/Sharur-Labs/sharur-sourcequery/pull/60)
and [v0.2 grammar](https://github.com/Sharur-Labs/sharur-sourcequery/blob/df7bf0ea7a3aa66f712eb3325c9f4143c4bf40a9/docs/rules.md)
describe the available predicates and their limits.
