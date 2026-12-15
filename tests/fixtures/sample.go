package sample

import (
	"bufio"
	"context"
	"io"
	"log"
	"os"
	"os/exec"
	"os/signal"
	"runtime"
	"runtime/debug"
	"syscall"
	"unsafe"
)

func sample(value string) {
	os.Remove(value)
	os.RemoveAll(value)
	os.Rename(value, "replacement")
	os.Chmod(value, 0o600)
	os.Chown(value, 1000, 1000)
	os.WriteFile(value, []byte{'s'}, 0o600)
	os.Truncate(value, 0)
	os.Chdir(value)
	os.Setenv("SOURCEQUERY_SAMPLE", value)
	os.Unsetenv(value)
	unrelated(value)
}

func storage(value int, ptr *byte) {
	syscall.Mmap(0, 0, value, syscall.PROT_READ, syscall.MAP_PRIVATE)
	unsafe.Slice(ptr, value)
	unsafe.String(ptr, value)
	unsafe.Add(unsafe.Pointer(ptr), value)
	os.Exit(value)
}

func release(value []byte) {
	syscall.Munmap(value)
}

func decode(value []byte, dest any) {
	json.Unmarshal(value, dest)
	xml.Unmarshal(value, dest)
	yaml.Unmarshal(value, dest)
}

func reader(value io.Reader) {
	gob.NewDecoder(value)
}

func wrapDescriptor(value uintptr) {
	os.NewFile(value, "sample")
}

func closeDescriptor(value int) {
	syscall.Close(value)
}

func duplicateDescriptor(value int) {
	syscall.Dup(value)
}

func setProcessLimit(value int, limits *syscall.Rlimit) {
	syscall.Setrlimit(value, limits)
}

func setFinalizer(value *[32]byte, finalizer func(*[32]byte)) {
	runtime.SetFinalizer(value, finalizer)
}

func addCleanup(value *[32]byte, cleanup func(int), resource int) {
	runtime.AddCleanup(value, cleanup, resource)
}

func keepAlive(value *[32]byte) {
	runtime.KeepAlive(value)
}

func ignoreSignal(value os.Signal) {
	signal.Ignore(value)
}

func createFile(value string) {
	os.Create(value)
}

func createTemporaryFile(value string) {
	os.CreateTemp(value, "sample-*")
}

func setCrashOutput(value *os.File) {
	debug.SetCrashOutput(value, debug.CrashOptions{})
}

func openTruncatedFile(value string) {
	os.OpenFile(value, os.O_WRONLY|os.O_TRUNC, 0o600)
}

func makeTemporaryDirectory(value string) {
	os.MkdirTemp(value, "sample-*")
}

func bufferOutput(value io.Writer) {
	bufio.NewWriter(value)
}

func logFatal(value string) {
	log.Fatal(value)
}

func logFatalFormat(value string) {
	log.Fatalf("%s", value)
}

func logFatalLine(value string) {
	log.Fatalln(value)
}

func setParallelism(value int) {
	runtime.GOMAXPROCS(value)
}

func setGCPercent(value int) {
	debug.SetGCPercent(value)
}

func setMemoryLimit(value int64) {
	debug.SetMemoryLimit(value)
}

func notifySignals(value chan<- os.Signal) {
	signal.Notify(value, os.Interrupt)
}

func notifyContext(value context.Context) {
	signal.NotifyContext(value, os.Interrupt)
}

func commandWithContext(value context.Context) {
	exec.CommandContext(value, "sample-command")
}

func noArguments() {
	os.Clearenv()
	runtime.Goexit()
}
