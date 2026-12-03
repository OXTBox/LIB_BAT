#!/bin/bash
# gif_log.sh [SETTINGS] [--new]: the GIF Log maker (LIB_GIF/python/gif_log.py) with xtalk_py's Python.
# SETTINGS: a file in LIB_GIF/settings (name with or without .txt; default giant_gallery) or a path.
# The log goes to LIB_GIF/GIF_LOGS/GIF_LOG_<MM_DD_YYYY>-NNNN; its page is index.html inside.
set -u
GIF="$HOME/projects/LIB_GIF"
PYDIR="${XTALK_PY:-$HOME/projects/xtalk_py}"
SET="${1:-giant_gallery}"
shift || true
[ -f "$SET" ] || SET="$GIF/settings/${SET%.txt}.txt"
[ -f "$SET" ] || { echo "no settings file: $SET"; exit 1; }
SET="$(realpath "$SET")"
cd "$PYDIR" || exit 1
exec "$PYDIR/.venv/bin/python" -I "$GIF/python/gif_log.py" "$SET" "$@"
