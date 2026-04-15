#!/usr/bin/env bash
set -euo pipefail
for s in apps/*; do [ -f "$s/Dockerfile" ] && echo "Build $s"; done
