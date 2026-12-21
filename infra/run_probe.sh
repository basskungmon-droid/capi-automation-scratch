#!/usr/bin/env bash
set -euo pipefail
echo "Unsafe shell dynamic eval of $1"
eval "$1"
