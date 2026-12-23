/* What mt-actions asks of FreeRTOS, for measuring only: one task, so locks need not lock. A mutex has
 * the size it has on the device (ESP-IDF 6.1, ESP32), as every plugin holds one. */
#pragma once
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>

typedef void* TaskHandle_t;
typedef int BaseType_t;
typedef unsigned int TickType_t;
typedef struct { char queue[84]; }* SemaphoreHandle_t;
#define portMAX_DELAY 0xffffffffu
#define pdTRUE 1

static inline TaskHandle_t xTaskGetCurrentTaskHandle(void) { return (TaskHandle_t)1; }
static inline void vTaskDelay(TickType_t ticks) { (void)ticks; }
static inline SemaphoreHandle_t xSemaphoreCreateMutex(void) { return calloc(1, sizeof(*(SemaphoreHandle_t)0)); }
static inline SemaphoreHandle_t xSemaphoreCreateRecursiveMutex(void) { return xSemaphoreCreateMutex(); }
static inline BaseType_t xSemaphoreTake(SemaphoreHandle_t s, TickType_t t) { (void)s; (void)t; return pdTRUE; }
static inline BaseType_t xSemaphoreGive(SemaphoreHandle_t s) { (void)s; return pdTRUE; }
static inline BaseType_t xSemaphoreTakeRecursive(SemaphoreHandle_t s, TickType_t t) { (void)s; (void)t; return pdTRUE; }
static inline BaseType_t xSemaphoreGiveRecursive(SemaphoreHandle_t s) { (void)s; return pdTRUE; }
static inline TaskHandle_t xSemaphoreGetMutexHolder(SemaphoreHandle_t s) { (void)s; return NULL; }
static inline void vSemaphoreDelete(SemaphoreHandle_t s) { free(s); }
static inline void mta_shim_log(const char* level, const char* tag, const char* format, ...) {
    va_list args;
    va_start(args, format);
    fprintf(stderr, "%s %s: ", level, tag);
    vfprintf(stderr, format, args);
    fputc('\n', stderr);
    va_end(args);
}
