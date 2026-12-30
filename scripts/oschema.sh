#!/usr/bin/env bash
# `oschema` for this repo. It has no domain of its own: `http` belongs to the library webrpc, which brings its own
# code. Its schema is here only for hero_router, and must be the same. `gen` packs the files of the site.
#   scripts/oschema.sh gen|check SCHEMAS NAME DIR PKG      (as the Makefile calls it)
#   scripts/oschema.sh meta HOME NAME DIR PKG COMMIT
set -euo pipefail
tool=${OSCHEMA_REPO:-$HOME/hero/code/blood_oschema}/target/bin/oschema
[ "$1" != meta ] || exec "$tool" "$@"
[ "$1" != gen ] || python3 "$(dirname "$0")/assets.py"
diff -r lib/webrpc/oschemas/http "$2/http" >&2 || { echo "$2/http is not the one of webrpc: copy it" >&2; exit 1; }
