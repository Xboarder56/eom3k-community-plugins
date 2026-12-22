#!/bin/sh
# Builds the program that measures what a plugin holds in the device's memory (measure.c).
# usage: tools/plugin_memory/build.sh <output file>
# Needs git, the network, and a gcc that makes 32-bit programs (Ubuntu: gcc-multilib).
# The runtime is the one in the firmware, at the commit and with the switches of firmware 2.1.3: set
# both again when a new firmware changes them (lib/mt-actions and platformio.ini there).
set -eu
RUNTIME=https://github.com/Xboarder56/mt-actions.git
RUNTIME_COMMIT=ae68e9386528497e3dacff3dce6d9c24e9ed0519
CJSON=https://github.com/DaveGamble/cJSON.git
CJSON_COMMIT=c859b25da02955fef659d658b8f324b5cde87be3 # v1.7.19, as in the firmware
SWITCHES="-DMTA_LOAD_ARENA=1 -DMTA_CODE_IN_IRAM=1"

out=$1
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)

get() { # <url> <commit> <folder>
    git init -q "$3"
    git -C "$3" fetch -q --depth 1 "$1" "$2"
    git -C "$3" -c advice.detachedHead=false checkout -q FETCH_HEAD
    [ "$(git -C "$3" rev-parse HEAD)" = "$2" ]
}
get "$RUNTIME" "$RUNTIME_COMMIT" "$work/runtime"
get "$CJSON" "$CJSON_COMMIT" "$work/cjson"

# -malign-double: 8-byte numbers are aligned as on the device.
gcc -m32 -malign-double -O1 -w -std=gnu11 -D_GNU_SOURCE $SWITCHES '-DMTA_RTOS_SHIM="device.h"' \
    -I"$here" -I"$work/runtime/include" -I"$work/cjson" \
    "$work"/runtime/src/*.c "$here/measure.c" "$here/heap.c" "$work/cjson/cJSON.c" -lm -o "$out"
