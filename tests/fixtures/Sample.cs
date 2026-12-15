using System;
using System.IO;
using System.Runtime.InteropServices;
using System.Threading;
using System.Threading.Tasks;

class Sample
{
    static void sample(string value)
    {
        File.Delete(value);
        File.Move(value, "destination.txt");
        File.Replace(value, "destination.txt", "backup.txt");
        File.WriteAllText(value, "text");
        File.AppendAllText(value, "text");
        Directory.Delete(value, true);
        Directory.SetCurrentDirectory(value);
        Environment.SetEnvironmentVariable("SAMPLE_VARIABLE", value);
        Environment.FailFast(value);
        unrelated(value);
    }

    static void unrelated(string value) { }

    static void storage(int value)
    {
        Marshal.AllocHGlobal(value);
        Marshal.AllocCoTaskMem(value);
        Environment.Exit(value);
    }

    static void release(IntPtr value, byte[] data)
    {
        Marshal.ReAllocHGlobal(value, IntPtr.Zero);
        Marshal.FreeHGlobal(value);
        Marshal.Copy(value, data, 0, data.Length);
        Marshal.FreeCoTaskMem(value);
    }

    static void decode(string value)
    {
        JsonSerializer.Deserialize(value, typeof(string));
        JsonConvert.DeserializeObject(value);
        JsonDocument.Parse(value);
    }

    static void file_state(string value)
    {
        File.ReadAllBytes(value);
        File.SetAttributes(value, FileAttributes.ReadOnly);
        File.SetUnixFileMode(value, UnixFileMode.UserRead | UnixFileMode.UserWrite);
    }

    static void console_output(TextWriter value)
    {
        Console.SetOut(value);
    }

    static void runtime(int value)
    {
        GC.Collect(value);
        ThreadPool.SetMinThreads(value, 1);
    }

    static void memory_pressure(long value)
    {
        GC.AddMemoryPressure(value);
        GC.RemoveMemoryPressure(value);
    }

    static void file_handle(string value)
    {
        File.Create(value);
    }

    static void managed_handle(object value)
    {
        GCHandle.Alloc(value);
    }

    static void overwrite_file(string value)
    {
        File.OpenWrite(value);
        File.WriteAllBytes(value, new byte[0]);
        File.Open(value, FileMode.Truncate);
        File.Copy(value, "duplicate.txt", true);
    }

    static void pause_thread(int value)
    {
        Thread.Sleep(value);
    }

    static void wait_for_tasks(Task[] value)
    {
        Task.WaitAll(value);
    }

    static void wait_on_monitor(object value)
    {
        Monitor.Enter(value);
        Monitor.Wait(value);
    }

    static void limit_thread_pool(int value)
    {
        ThreadPool.SetMaxThreads(value, 1);
    }

    static void skip_finalizer(object value)
    {
        GC.SuppressFinalize(value);
    }

    static void console_input(TextReader value)
    {
        Console.SetIn(value);
    }

    static void console_error(TextWriter value)
    {
        Console.SetError(value);
    }

    static unsafe void allocate_native(nuint value)
    {
        NativeMemory.Alloc(value);
    }

    static unsafe void resize_native(void* value)
    {
        NativeMemory.Realloc(value, 16);
    }

    static unsafe void release_native(void* value)
    {
        NativeMemory.Free(value);
    }

    static void noArguments() {
        GC.WaitForPendingFinalizers();
        GC.EndNoGCRegion();
    }
}
