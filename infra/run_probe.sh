#!/usr/bin/env bash
set -euo pipefail
if (($# == 0)); then
    echo "Usage: $0 command [arguments...]" >&2
    exit 1
fi
echo "Running probe command: $1"
"$@"
