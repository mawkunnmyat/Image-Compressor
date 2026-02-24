#!/usr/bin/env bash
# Run the image compressor with the project's Python (venv or system python3).
# Usage: ./run.sh   or   bash run.sh
set -e
cd "$(dirname "$0")"
if [[ -x .venv/bin/python ]]; then
  exec .venv/bin/python image_compressor.py "$@"
else
  exec python3 image_compressor.py "$@"
fi
