function sample(value: string) {
  Deno.remove(value);
  Deno.removeSync(value);
  Deno.truncate(value);
  Deno.truncateSync(value);
  Deno.create(value);
  Deno.createSync(value);
  Deno.chdir(value);
  Deno.env.delete(value);
  unrelated(value);
}

function processControl(value: number) {
  Deno.exit(value);
  Deno.kill(value, "SIGTERM");
}

function write(value: string) {
  Deno.writeFile(value, data);
  Deno.writeTextFile(value, "sample");
  Deno.env.set("EXAMPLE", value);
}

function decode(value: string) {
  YAML.parse(value);
  JSON.parse(value);
}

function filesystemChanges(value: string) {
  Deno.rename(value, "sample-renamed");
  Deno.chmod(value, 0o600);
  Deno.chown(value, 1000, null);
}

function creationMask(value: number) {
  Deno.umask(value);
}

function runtimePermissions(value: Deno.PermissionDescriptor) {
  Deno.permissions.request(value);
  Deno.permissions.revoke(value);
}

function nativeLibrary(value: string) {
  Deno.dlopen(value, {});
}

function openFile(value: string) {
  Deno.open(value);
}

function replaceFiles(value: string, source: string, data: Uint8Array) {
  Deno.openSync(value);
  Deno.renameSync(source, value);
  Deno.copyFile(source, value);
  Deno.writeFileSync(value, data);
  Deno.writeTextFileSync(value, "sample");
}

function readSetting(value: string) {
  Deno.env.get(value);
}

function watchFiles(value: string) {
  Deno.watchFs(value);
}

function makeTemporaryDirectory(value: Deno.MakeTempOptions) {
  Deno.makeTempDir(value);
}

function noArguments() {
  Deno.stdin.close();
  Deno.stdout.close();
}
