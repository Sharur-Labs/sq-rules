require "fiddle"
require "fileutils"

def sample(value)
  File.delete(value)
  Dir.rmdir(value)
  FileUtils.rm_rf(value)
  File.rename(value, "destination")
  File.write(value, "content")
  File.truncate(value, 0)
  File.chmod(0o600, value)
  Dir.chdir(value)
  unrelated(value)
end

def storage(value)
  Fiddle.malloc(value)
  Fiddle.realloc(value, 32)
  Fiddle.free(value)
end

def process_control(value)
  Process.exit!(value)
  Process.kill("TERM", value)
end

def decode(value)
  Marshal.load(value)
  Marshal.restore(value)
  YAML.load(value)
  YAML.unsafe_load(value)
  Psych.load(value)
end

def file_resources(value)
  IO.sysopen(value)
  IO.for_fd(value)
  Tempfile.create(value)
end

def child_processes(value)
  Process.detach(value)
  Process.waitpid(value)
end

def process_settings(value)
  Process.setrlimit(value, 1024)
  Signal.trap(value, "DEFAULT")
  Dir.chroot(value)
end

def temporary_directory(value)
  Dir.mktmpdir(value)
end

def persistent_store(value)
  PStore.new(value)
end

def file_operations(value)
  File.open(value, "w")
  File.read(value)
  File.umask(value)
  FileUtils.cp_r(value, "destination")
  IO.copy_stream("source", value)
  IO.select(value)
end

def replace_process_state(value)
  Process.exec(value)
  ENV.replace(value)
end

def thread_operations(value)
  Thread.kill(value)
  Thread.handle_interrupt(value) {}
end

def noArguments
  ENV.clear()
  GC.disable()
end
