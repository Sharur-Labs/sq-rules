import ctypes
import mmap
import os
import shutil


def sample(value):
    os.remove(value)
    os.rmdir(value)
    shutil.rmtree(value)
    os.replace(value, "replacement")
    os.fsync(value)
    os.putenv(value, "example")
    os.unsetenv(value)
    os._exit(value)
    unrelated(value)


def storage(value, dest, src):
    ctypes.create_string_buffer(value)
    ctypes.memmove(dest, src, value)
    ctypes.memset(dest, 0, value)
    mmap.mmap(-1, value)


def update(value):
    os.kill(value, 0)
    os.unlink(value)
    os.chmod(value, 0o600)


def decode(value):
    pickle.load(value)
    pickle.loads(value)
    pickle.Unpickler(value)
    marshal.load(value)
    marshal.loads(value)
    yaml.load(value, Loader=loader)
    yaml.load_all(value, Loader=loader)
    yaml.full_load(value)
    yaml.full_load_all(value)
    yaml.unsafe_load(value)
    yaml.unsafe_load_all(value)
    yaml.loads(value)
    joblib.load(value)


def file_resources(value):
    os.truncate(value, 4096)
    os.chown(value, 1000, 1000)
    shutil.copyfile(value, "destination")
    shelve.open(value)


def process_resources(value):
    os.dup2(value, 4)
    os.setuid(value)
    os.umask(value)
    ctypes.CDLL(value)


def close_descriptor(value):
    os.close(value)


def temporary_file(value):
    tempfile.mkstemp(value)


def raw_file_operations(value):
    os.open(value, os.O_WRONLY | os.O_TRUNC)
    os.write(value, b"content")
    os.ftruncate(value, 0)
    os.set_blocking(value, True)


def directory_operations(value):
    os.removedirs(value)
    os.chdir(value)


def process_operations(value):
    os.execv(value, ["program"])
    os.waitpid(value, 0)
    signal.signal(value, signal.SIG_DFL)
    multiprocessing.set_start_method(value)
    subprocess.run(value)
    resource.setrlimit(value, (1024, 1024))


def decompress_bytes(value):
    gzip.decompress(value)


def noArguments():
    os.abort()
    gc.disable()
