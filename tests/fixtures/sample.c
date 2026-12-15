#define _POSIX_C_SOURCE 200809L

#include <fcntl.h>
#include <pthread.h>
#include <stdio.h>
#include <stdarg.h>
#include <wchar.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

void unrelated(const char *value);

void sample(const char *value)
{
    unlink(value);
    rmdir(value);
    renameat(AT_FDCWD, value, AT_FDCWD, "replacement");
    truncate(value, 0);
    chmod(value, 0600);
    chown(value, 1000, 1000);
    chdir(value);
    setenv(value, "example", 1);
    unsetenv(value);
    unrelated(value);
}

void storage(size_t value, void *ptr, const void *src)
{
    malloc(value);
    calloc(value, 1);
    realloc(ptr, value);
    aligned_alloc(16, value);
    memcpy(ptr, src, value);
    memmove(ptr, src, value);
    memset(ptr, 0, value);
    mmap(NULL, value, PROT_READ, MAP_PRIVATE, 0, 0);
    munmap(ptr, value);
}

void release(void *value)
{
    free(value);
}

void terminate(int value)
{
    _Exit(value);
}

void decode(const char *value) {
    json_loads(value, 0, NULL);
    json_loadb(value, 64, 0, NULL);
}

void read_document(yaml_parser_t *value, yaml_document_t *document) {
    yaml_parser_load(value, document);
}

void stream_descriptor(int value)
{
    fdopen(value, "r");
}

void redirect_stream(const char *value, FILE *stream)
{
    freopen(value, "r", stream);
}

void buffer_stream(char *value, FILE *stream, size_t size)
{
    setvbuf(stream, value, _IOFBF, size);
}

void replace_descriptor(int value, int target)
{
    dup2(value, target);
}

void change_directory(int value)
{
    fchdir(value);
}

void change_creation_mask(mode_t value)
{
    umask(value);
}

void remove_shared_memory(const char *value)
{
    shm_unlink(value);
}

void sync_mapping(void *value, size_t length)
{
    msync(value, length, MS_SYNC);
}

void close_stream(FILE *value)
{
    fclose(value);
}

void copy_text(const char *value, char *dest, size_t count) {
    strcpy(dest, value);
    strncpy(dest, value, count);
    strcat(dest, value);
    strncat(dest, value, count);
}

void copy_wide_text(const wchar_t *value, wchar_t *dest, size_t count) {
    wcscpy(dest, value);
    wcsncpy(dest, value, count);
    wcscat(dest, value);
    wcsncat(dest, value, count);
}

void format_text(char *value, const char *text, size_t capacity) {
    sprintf(value, "%s", text);
    snprintf(value, capacity, "%s", text);
}

void format_arguments(char *value, size_t capacity, va_list first, va_list second) {
    vsprintf(value, "%s", first);
    vsnprintf(value, capacity, "%s", second);
}

void split_text(char *value) {
    strtok(value, ",");
}

void posix_strings(const char *value, char *dest, size_t count) {
    stpcpy(dest, value);
    stpncpy(dest, value, count);
    strdup(value);
    strndup(value, count);
}

void legacy_input(char *value) {
    gets(value);
}

void open_for_replacement(const char *value)
{
    fopen(value, "w");
    openat(AT_FDCWD, value, O_WRONLY | O_TRUNC);
}

void shrink_and_sync_descriptor(int value)
{
    ftruncate(value, 0);
    fsync(value);
}

void write_stream_items(FILE *value, const void *items, size_t size, size_t count)
{
    fwrite(items, size, count, value);
    fflush(value);
}

void detach_thread(pthread_t value)
{
    pthread_detach(value);
}

void cancel_thread(pthread_t value)
{
    pthread_cancel(value);
}

void wait_for_condition(pthread_cond_t *value, pthread_mutex_t *mutex)
{
    pthread_cond_wait(value, mutex);
}

void release_mutex(pthread_mutex_t *value)
{
    pthread_mutex_destroy(value);
}

void noArguments(void) {
    abort();
    clearenv();
}
