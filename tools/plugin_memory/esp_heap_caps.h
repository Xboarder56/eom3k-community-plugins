/* The memory only whole words can be read from and written to: heap.c counts it apart. */
#pragma once
#include <stddef.h>
#define MALLOC_CAP_32BIT 1
#define MALLOC_CAP_INTERNAL 2
void* heap_caps_malloc(size_t size, unsigned caps);
