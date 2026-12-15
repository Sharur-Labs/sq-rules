#include <algorithm>
#include <atomic>
#include <condition_variable>
#include <csetjmp>
#include <cstdarg>
#include <cstdio>
#include <cwchar>
#include <format>
#include <clocale>
#include <csignal>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <exception>
#include <filesystem>
#include <memory>
#include <memory_resource>
#include <mutex>
#include <new>
#include <string>
#include <utility>

void unrelated(const char *value);

void sample(const char *value) {
    std::filesystem::remove(value);
    std::filesystem::remove_all(value);
    std::filesystem::rename(value, "replacement.txt");
    std::filesystem::resize_file(value, 0);
    std::filesystem::permissions(value, std::filesystem::perms::owner_read);
    std::filesystem::current_path(value);
    std::filesystem::copy_file(value, "copy.txt");
    std::filesystem::create_symlink(value, "sample-link");
    unrelated(value);
}

void storage(std::size_t value, void *ptr, const void *src) {
    std::malloc(value);
    std::calloc(value, 1);
    std::realloc(ptr, value);
    std::aligned_alloc(16, value);
    std::memcpy(ptr, src, value);
    std::memmove(ptr, src, value);
    std::memset(ptr, 0, value);
}

void release(void *value) {
    std::free(value);
}

void terminate(int value) {
    std::exit(value);
    std::quick_exit(value);
}

void decode(const char *value) {
    nlohmann::json::parse(value);
    YAML::Load(value);
    YAML::LoadFile(value);
}

void object_lifetime(std::string *value) {
    std::uninitialized_default_construct_n(value, 1);
    std::destroy_at(value);
}

void process_handlers(std::terminate_handler value) {
    std::set_new_handler(value);
    std::set_terminate(value);
}

void signal_disposition(int value) {
    std::signal(value, SIG_DFL);
}

void process_locale(const char *value) {
    std::setlocale(LC_ALL, value);
}

void format_calendar_time(const std::tm *value) {
    std::asctime(value);
}

void pointer_to_live_object(int *value) {
    std::launder(value);
}

void copy_text(const char *value, char *dest, size_t count) {
    std::strcpy(dest, value);
    std::strncpy(dest, value, count);
    std::strcat(dest, value);
    std::strncat(dest, value, count);
}

void copy_wide_text(const wchar_t *value, wchar_t *dest, size_t count) {
    std::wcscpy(dest, value);
    std::wcsncpy(dest, value, count);
    std::wcscat(dest, value);
    std::wcsncat(dest, value, count);
}

void format_text(char *value, const char *text, size_t capacity) {
    std::sprintf(value, "%s", text);
    std::snprintf(value, capacity, "%s", text);
}

void format_arguments(char *value, size_t capacity, va_list first, va_list second) {
    std::vsprintf(value, "%s", first);
    std::vsnprintf(value, capacity, "%s", second);
}

void split_text(char *value) {
    std::strtok(value, ",");
}

void copy_range(const char *value, const char *end, char *out, size_t count) {
    std::copy(value, end, out);
    std::copy_n(value, count, out);
    std::copy_backward(value, end, out);
}

void format_range(char *value, size_t count) {
    std::format_to(value, "{}", count);
    std::format_to_n(value, count, "{}", count);
}

void copy_and_link_path(const std::filesystem::path &value) {
    std::filesystem::copy(value, "copy-tree", std::filesystem::copy_options::recursive);
    std::filesystem::create_hard_link(value, "hard-link");
}

void open_cpp_stream(const char *value) {
    std::fopen(value, "w");
}

void flush_cpp_stream(std::FILE *value) {
    std::fflush(value);
}

void exit_immediately(int value) {
    std::_Exit(value);
}

void jump_to_checkpoint(std::jmp_buf &value) {
    std::longjmp(value, 1);
}

void register_exit_handler(void (*value)()) {
    std::atexit(value);
}

void install_default_resource(std::pmr::memory_resource *value) {
    std::pmr::set_default_resource(value);
}

void wait_for_atomic_change(const std::atomic<int> *value) {
    std::atomic_wait(value, 0);
}

void notify_waiters_at_exit(std::condition_variable &value, std::unique_lock<std::mutex> lock) {
    std::notify_all_at_thread_exit(value, std::move(lock));
}

void noArguments() {
    std::abort();
    std::terminate();
}
