#!/usr/bin/env bash
set -euo pipefail
IMAGE="${1:?Usage: $0 disk-image}"
echo "== File identification =="
file "$IMAGE"
echo
echo "== Partition layout =="
command -v mmls >/dev/null 2>&1 && mmls "$IMAGE" || echo "mmls not installed"
command -v fdisk >/dev/null 2>&1 && fdisk -l "$IMAGE" || echo "fdisk not installed"
echo
echo "== File signatures =="
command -v binwalk >/dev/null 2>&1 && binwalk "$IMAGE" || echo "binwalk not installed"
echo
echo "== Filesystem listing =="
command -v fls >/dev/null 2>&1 && fls -r "$IMAGE" || echo "fls not installed"
echo
echo "Preserve the original image and work on a forensic copy."
