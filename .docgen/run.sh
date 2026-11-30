#!/bin/sh
# Rebuilds every doc page from the plugin source + the hand-written c_*.py content.
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../../UMGToolkit/Source"
python "$HERE/extract.py" "$SRC" "$HERE/api.json"
python "$HERE/gen.py" "$HERE/.." "$HERE/../../UMGToolkit/GIF_LIST.md"
