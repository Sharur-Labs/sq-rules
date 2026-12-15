function sample(value) {
  process.exit(value);
  process.kill(value);
  fs.unlinkSync(value);
  fs.rmSync(value);
  fs.renameSync(value, "replacement.txt");
  fs.truncateSync(value);
  fs.writeFileSync(value, "sample");
  fs.appendFileSync(value, "sample");
  fs.chmodSync(value, 0o600);
  unrelated(value);
}

function storage(value) {
  Buffer.alloc(value);
  Buffer.allocUnsafe(value);
  Buffer.allocUnsafeSlow(value);
}

function render(value) {
  document.write(value);
  document.writeln(value);
}

function asyncFiles(value, callback) {
  fs.rm(value, callback);
  fs.unlink(value, callback);
  fs.writeFile(value, "sample", callback);
}

function decode(value) {
  JSON.parse(value);
  yaml.load(value);
}

function processSettings(value) {
  process.chdir(value);
  process.umask(value);
}

function syncFiles(value, source, owner, group) {
  fs.openSync(value);
  fs.copyFileSync(source, value);
  fs.chownSync(value, owner, group);
}

function decodeBuffers(value) {
  v8.deserialize(value);
  zlib.gunzipSync(value);
}

function closeFileDescriptor(value) {
  fs.closeSync(value);
}

function promiseFiles(value, source) {
  fs.promises.rm(value);
  fs.promises.writeFile(value, "sample");
  fs.promises.rename(source, value);
  fs.promises.open(value);
}

function fileChanges(value, source) {
  fs.cpSync(source, value);
  fs.createWriteStream(value);
}

function truncateDescriptor(value) {
  fs.ftruncateSync(value);
}

function runAndWait(value) {
  child_process.spawnSync(value);
}

function noArguments() {
  process.abort();
  process.disconnect();
}
