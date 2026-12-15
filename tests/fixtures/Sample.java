import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.OutputStream;
import java.io.PrintStream;
import java.nio.ByteBuffer;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.attribute.PosixFilePermission;
import java.nio.file.attribute.UserPrincipal;
import java.util.Locale;
import java.util.Properties;
import java.util.Set;
import java.util.TimeZone;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.Executors;

class Sample {
    private Path destination;
    private Set<PosixFilePermission> permissions;
    private UserPrincipal owner;

    void sample(Path value) throws IOException {
        Files.delete(value);
        Files.deleteIfExists(value);
        Files.move(value, destination);
        Files.copy(value, destination);
        Files.write(value, new byte[0]);
        Files.writeString(value, "content");
        Files.createDirectories(value);
        Files.setPosixFilePermissions(value, permissions);
        Files.setOwner(value, owner);
        unrelated(value);
    }

    private void unrelated(Path value) {}

    void storage(int value, byte[] src, byte[] dest) {
        ByteBuffer.allocate(value);
        ByteBuffer.allocateDirect(value);
        System.arraycopy(src, 0, dest, 0, value);
        System.exit(value);
    }

    void properties(String value) {
        System.setProperty("sample", value);
        System.clearProperty(value);
    }

    void decode(String value) throws IOException {
        mapper.readValue(value, String.class);
        gson.fromJson(value, String.class);
    }

    void reader(InputStream value) throws IOException {
        new ObjectInputStream(value);
    }

    void redirectInput(InputStream value) {
        System.setIn(value);
    }

    void replaceProperties(Properties value) {
        System.setProperties(value);
    }

    void loading(String value) throws ClassNotFoundException {
        System.loadLibrary(value);
        Class.forName(value);
    }

    void fileResources(Path value) throws IOException {
        Files.readAllBytes(value);
        Files.newOutputStream(value);
        Files.list(value);
    }

    void writer(OutputStream value) throws IOException {
        new ObjectOutputStream(value);
    }

    void directoryTree(Path value) throws IOException {
        Files.walk(value);
        Files.createTempFile(value, "sample", ".tmp");
    }

    void bufferedFileAccess(Path value) throws IOException {
        Files.newBufferedWriter(value);
        Files.newDirectoryStream(value);
        Files.readAllLines(value);
    }

    void openFileOutput(String value) throws IOException {
        new FileOutputStream(value);
    }

    void redirectOutput(PrintStream value) {
        System.setOut(value);
        System.setErr(value);
    }

    void changeLocale(Locale value) {
        Locale.setDefault(value);
    }

    void changeTimeZone(TimeZone value) {
        TimeZone.setDefault(value);
    }

    void pauseThread(long value) throws InterruptedException {
        Thread.sleep(value);
    }

    void createWorkerPool(int value) {
        Executors.newFixedThreadPool(value);
    }

    void startTask(Runnable value) {
        CompletableFuture.runAsync(value);
    }

    static void noArguments() {
        Thread.interrupted();
        System.gc();
    }
}
