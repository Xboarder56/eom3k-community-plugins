/* malloc and friends for the whole program, counting while `heap_counts` is set what each block costs
 * on the device: 4 bytes in front of it, its size rounded up to 4, and at least 12 (ESP-IDF's heap on
 * the ESP32). Gaps between blocks are not counted. */
#include "esp_heap_caps.h"
#include <stdint.h>
#include <string.h>

extern void* __libc_malloc(size_t);
extern void __libc_free(void*);

int heap_counts;
long heap_held[2]; /* ordinary memory; memory for whole words */

typedef struct {
    uint32_t size;
    uint32_t kind; /* 0: not counted, else 1 + the index above */
} head_t;          /* 8 bytes, so that what follows is as aligned as before */

static long cost(size_t size) {
    size_t rounded = (size + 3) & ~(size_t)3;
    return (long)(rounded < 12 ? 12 : rounded) + 4;
}

static void* take(size_t size, uint32_t kind) {
    head_t* head = __libc_malloc(size + sizeof(head_t));
    if (head == NULL) return NULL;
    head->size = (uint32_t)size;
    head->kind = heap_counts ? kind : 0;
    if (head->kind) heap_held[head->kind - 1] += cost(size);
    return head + 1;
}

void* malloc(size_t size) { return take(size, 1); }
void* heap_caps_malloc(size_t size, unsigned caps) { (void)caps; return take(size, 2); }

void free(void* block) {
    if (block == NULL) return;
    head_t* head = (head_t*)block - 1;
    if (head->kind) heap_held[head->kind - 1] -= cost(head->size);
    __libc_free(head);
}

void* calloc(size_t count, size_t each) {
    if (each != 0 && count > SIZE_MAX / each) return NULL;
    void* block = malloc(count * each);
    if (block != NULL) memset(block, 0, count * each);
    return block;
}

void* realloc(void* block, size_t size) {
    if (block == NULL) return malloc(size);
    void* moved = malloc(size);
    if (moved == NULL) return NULL;
    size_t had = ((head_t*)block - 1)->size;
    memcpy(moved, block, had < size ? had : size);
    free(block);
    return moved;
}
