/* Loads plugin files with the device's own loader, as the firmware does (load_entry in its
 * src/system/action_manager.c), and prints what each then holds: a line "<bytes of ordinary memory>
 * <bytes of code> <file>". A driver for a Bluetooth toy is counted with one toy connected.
 * Built as a 32-bit program, so that pointers and structures have the device's sizes. */
#include "cJSON.h"
#include "mt_actions.h"
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

_Static_assert(sizeof(void*) == 4, "build it with -m32");

extern int heap_counts;
extern long heap_held[2];

/* The firmware's plugin_entry_t: three pointers, version (24), warning's number (9), a bool; and the
 * list's node. */
enum { ENTRY_BYTES = 48, NODE_BYTES = 8 };

static size_t read_file(void* user, size_t offset, void* buffer, size_t size) {
    int fd = *(int*)user;
    size_t done = 0;
    if (lseek(fd, (off_t)offset, SEEK_SET) < 0) return 0;
    while (done < size) {
        ssize_t got = read(fd, (char*)buffer + done, size - done);
        if (got <= 0) break;
        done += (size_t)got;
    }
    return done;
}

static int measure(const char* path) {
    int fd = open(path, O_RDONLY);
    off_t size = fd < 0 ? -1 : lseek(fd, 0, SEEK_END);
    if (size <= 0) {
        fprintf(stderr, "%s: cannot be read\n", path);
        return 1;
    }
    mta_source_t source = { .read = read_file, .user = &fd, .size = (size_t)size, .max_depth = 0 };
    mta_plugin_t* plugin = NULL;
    long before[2] = { heap_held[0], heap_held[1] };
    char card_path[96];

    heap_counts = 1;
    mta_load_result_t result = mta_load_plugin_stream(&plugin, &source);
    if (result == MTA_LOAD_OK) {
        mta_plugin_set_config(plugin, NULL);
        (void)!malloc(ENTRY_BYTES);
        (void)!malloc(NODE_BYTES);
        mta_scope_t* scope = mta_scope_create();
        if (scope != NULL) mta_init_scope_from_plugin_vars(plugin, scope);
    }
    heap_counts = 0;
    close(fd);
    if (result != MTA_LOAD_OK) {
        fprintf(stderr, "%s: the device's loader does not load it (%d)\n", path, (int)result);
        return 1;
    }
    /* Its path on the card. */
    snprintf(card_path, sizeof card_path, "/sdcard/plugins/%s/plugin.json", mta_plugin_get_name(plugin));
    heap_counts = 1;
    (void)!strdup(card_path);
    heap_counts = 0;
    printf("%ld %ld %s\n", heap_held[0] - before[0], heap_held[1] - before[1], path);
    return 0;
}

int main(int argc, char** argv) {
    int failed = argc < 2;
    mta_init_builtins();
    for (int i = 1; i < argc; i++) failed |= measure(argv[i]);
    return failed;
}
