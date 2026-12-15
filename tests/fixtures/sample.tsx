declare const unrelated: (value: string) => void;

export function sample(value: string) {
  localStorage.setItem('sample', value);
  localStorage.removeItem(value);
  sessionStorage.setItem('sample', value);
  sessionStorage.removeItem(value);
  navigator.clipboard.writeText(value);
  window.location.assign(value);
  window.location.replace(value);
  window.open(value);
  unrelated(value);

  return <span>{value}</span>;
}

function render(value: string) {
  dangerouslySetInnerHTML(value);
  dangerouslySetInnerHtml(value);
  Document.parseHTMLUnsafe(value);
  document.execCommand(value);
}

function propOnly(markup: string) {
  return <div dangerouslySetInnerHTML={{ __html: markup }} />;
}

function insert(value: string) {
  element.insertAdjacentHTML("beforeend", value);
  document.body.insertAdjacentHTML("beforeend", value);
  element.setHTMLUnsafe(value);
}

function requestUserMedia(value: MediaStreamConstraints) {
  navigator.mediaDevices.getUserMedia(value);
}

function requestDisplayMedia(value: DisplayMediaStreamOptions) {
  navigator.mediaDevices.getDisplayMedia(value);
}

function requestLocation(value: PositionCallback) {
  navigator.geolocation.getCurrentPosition(value);
  navigator.geolocation.watchPosition(value);
}

function writeClipboardItems(value: ClipboardItem[]) {
  navigator.clipboard.write(value);
}

function deleteDatabase(value: string) {
  indexedDB.deleteDatabase(value);
}

function readClipboard(value: object) {
  navigator.clipboard.read(value);
}

function shareContent(value: ShareData) {
  navigator.share(value);
}

function sendTelemetry(value: string) {
  navigator.sendBeacon("/telemetry", value);
}

function deleteOfflineCache(value: string) {
  caches.delete(value);
}

function openWritableFile(value: FileSystemCreateWritableOptions, fileHandle: FileSystemFileHandle) {
  fileHandle.createWritable(value);
}

function deleteDirectoryEntry(value: string, directoryHandle: FileSystemDirectoryHandle) {
  directoryHandle.removeEntry(value);
}

function replacePageState(value: object) {
  window.history.replaceState(value, "");
}

function noArguments() {
  localStorage.clear();
  sessionStorage.clear();
  navigator.clipboard.readText();
  navigator.clipboard.read();
}
