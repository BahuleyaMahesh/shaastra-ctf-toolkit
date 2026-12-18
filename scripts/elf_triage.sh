#!/usr/bin/env bash
set -euo pipefail
BIN="${1:?Usage: $0 ELF_BINARY}"
file "$BIN"
echo
readelf -h "$BIN"
echo
readelf -s "$BIN" | head -n 100
echo
strings -n 4 "$BIN" | head -n 200
echo
objdump -d -M intel "$BIN" | head -n 250
echo
echo "For dynamic analysis, use GDB in an isolated local environment."
