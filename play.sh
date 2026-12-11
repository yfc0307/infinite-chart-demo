#!/bin/sh
set -eu
demo_root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ ! -x "$demo_root/.venv/bin/python" ]; then
    printf '%s\n' 'Run python3.11 setup_demo.py in this folder first.' >&2
    exit 1
fi
exec "$demo_root/.venv/bin/python" "$demo_root/demo.py" "$@"
