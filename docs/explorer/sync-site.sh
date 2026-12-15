#!/usr/bin/env bash
# Copy the current snapshot, or rebuild it from the Turtle graph first.
# Override SITE_REPO when the personal website is checked out elsewhere.
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
site=${SITE_REPO:-"$HOME/CasasProjects/santiagocasas.github.io"}
case "${1:-}" in
  ""|--rebuild) ;;
  *) echo "Usage: $0 [--rebuild]" >&2; exit 2 ;;
esac
if [[ ! -e "$site/.git" || ! -f "$site/_config.yml" ]]; then
  echo "Website checkout not found at $site; set SITE_REPO." >&2
  exit 1
fi

if [[ ${1:-} == --rebuild ]]; then
  uv run --no-project --with rdflib python "$here/export_data.py"
fi

cd "$site"
target=cosmoonto/H0graph/index.html
mkdir -p "$(dirname "$target")"
tmp=$(mktemp "$(dirname "$target")/.index.XXXXXXXX")
trap 'rm -f "$tmp"' EXIT
if [[ -x node_modules/.bin/prettier ]]; then
  node_modules/.bin/prettier --stdin-filepath "$target" < "$here/index.html" > "$tmp"
else
  cp "$here/index.html" "$tmp"
fi
if [[ ! -s "$tmp" ]]; then
  echo "Refusing to publish an empty explorer." >&2
  exit 1
fi
if cmp -s "$tmp" "$target"; then
  echo "Already up to date: $PWD/$target"
else
  chmod 644 "$tmp"
  mv "$tmp" "$target"
  echo "Updated local website: $PWD/$target"
fi
