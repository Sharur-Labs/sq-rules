fn sample(value: &str) {
    std::fs::remove_file(value);
    std::fs::remove_dir(value);
    std::fs::remove_dir_all(value);
    std::fs::rename(value, "destination");
    std::fs::copy(value, "destination");
    std::fs::write(value, "content");
    std::fs::File::create(value);
    std::env::set_current_dir(value);
    unrelated(value);
}

unsafe fn storage(value: std::alloc::Layout, ptr: *mut u8) {
    std::alloc::alloc(value);
    std::alloc::alloc_zeroed(value);
    std::alloc::realloc(ptr, value, 32);
    std::alloc::dealloc(ptr, value);
}

unsafe fn copy(value: usize, src: *const u8, dest: *mut u8) {
    std::ptr::copy(src, dest, value);
    std::ptr::copy_nonoverlapping(src, dest, value);
    std::ptr::write_bytes(dest, 0, value);
}

fn terminate(value: i32) {
    std::process::exit(value);
}

fn decode(value: &str) {
    serde_json::from_str(value);
    serde_yaml::from_str(value);
}

fn decode_bytes(value: &[u8]) {
    serde_json::from_slice(value);
    bincode::deserialize(value);
}

fn forget<T>(value: T) {
    std::mem::forget(value);
}

fn manually_drop<T>(value: T) {
    std::mem::ManuallyDrop::new(value);
}

fn box_into_raw(value: Box<u8>) {
    std::boxed::Box::into_raw(value);
}

unsafe fn box_from_raw(value: *mut u8) {
    std::boxed::Box::from_raw(value);
}

fn cstring_into_raw(value: std::ffi::CString) {
    std::ffi::CString::into_raw(value);
}

unsafe fn cstring_from_raw(value: *mut std::ffi::c_char) {
    std::ffi::CString::from_raw(value);
}

fn fd_into_raw(value: std::fs::File) {
    std::os::fd::IntoRawFd::into_raw_fd(value);
}

unsafe fn take_initialized_value(value: std::mem::MaybeUninit<bool>) {
    unsafe {
        std::mem::MaybeUninit::assume_init(value);
    }
}

unsafe fn borrow_c_string(value: *const std::ffi::c_char) {
    unsafe {
        std::ffi::CStr::from_ptr(value);
    }
}

unsafe fn slices(value: *mut u8, len: usize) {
    std::slice::from_raw_parts(value, len);
    std::slice::from_raw_parts_mut(value, len);
}

unsafe fn take_vec(value: *mut u8, len: usize, capacity: usize) {
    Vec::from_raw_parts(value, len, capacity);
}

unsafe fn take_string(value: *mut u8, len: usize, capacity: usize) {
    String::from_raw_parts(value, len, capacity);
}

unsafe fn owned_text(value: Vec<u8>) {
    String::from_utf8_unchecked(value);
}

unsafe fn borrowed_text(value: &[u8]) {
    std::str::from_utf8_unchecked(value);
    std::ffi::CStr::from_bytes_with_nul_unchecked(value);
}

unsafe fn owned_c_string(value: Vec<u8>) {
    std::ffi::CString::from_vec_unchecked(value);
}

unsafe fn raw_storage(value: *mut u8) {
    std::ptr::read(value);
    std::ptr::write(value, 0);
    std::ptr::drop_in_place(value);
}

fn resize_file(value: u64, file: &std::fs::File) {
    std::fs::File::set_len(file, value);
}

fn set_truncate_option(value: bool, options: &mut std::fs::OpenOptions) {
    std::fs::OpenOptions::truncate(options, value);
}

fn buffer_output(value: std::fs::File) {
    std::io::BufWriter::new(value);
}

fn stop_child(value: &mut std::process::Child) {
    std::process::Child::kill(value);
}

fn wait_for_child(value: &mut std::process::Child) {
    std::process::Child::wait(value);
}

fn sleep_thread(value: std::time::Duration) {
    std::thread::sleep(value);
}

fn park_thread(value: std::time::Duration) {
    std::thread::park_timeout(value);
}

fn join_thread(value: std::thread::JoinHandle<()>) {
    std::thread::JoinHandle::join(value);
}

fn synchronous_channel(
    value: usize,
) -> (std::sync::mpsc::SyncSender<u8>, std::sync::mpsc::Receiver<u8>) {
    std::sync::mpsc::sync_channel(value)
}

fn noArguments() {
    std::process::abort();
    std::thread::park();
}
