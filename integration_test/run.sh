#!/usr/bin/env bash
# The installed site as a real service under hero_proc, and through hero_router as a proxy asks it. First: make run.
set -euo pipefail
name=www_blood_os
bin=${PATH_BIN:-$HOME/hero/bin}/$name
fail() { echo "WRONG: $*" >&2; exit 1; }
"$bin" --status >/dev/null || fail "it does not run: make run"
"$bin" --health >/dev/null || fail "it is not healthy"
n=0
while read -r path; do
    out=$("$bin" fetch "$path" 2>&1 >/dev/null | head -1) || true
    want=200; [ "$path" != /404 ] || want=404
    [ "$out" = $want ] || fail "$path: $out"
    n=$((n + 1))
done < <("$bin" pages)
[ $n -gt 15 ] || fail "only $n files"
"$bin" fetch / 2>/dev/null | grep -q "In love" || fail "the first page is another one"
# A picture comes over whole, the dark one and the light one.
for f in nav-desktop nav-desktop-light; do
    pic=$("$bin" pages | grep "/$f\.") || fail "no picture $f"
    "$bin" fetch "$pic" 2>/dev/null | cmp - "$(dirname "$0")/../server/assets/$f.webp" || fail "$f is not whole"
done
# Through the web entrance, when there is a door.
if door=$(curl -s -m 5 -H "Host: $name.localhost" http://127.0.0.1:8080/ 2>/dev/null) && grep -q "In love" <<<"$door"; then
    echo "also through blood_proxy"
fi
echo "ok: $n pages and files"
