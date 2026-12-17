#!/usr/bin/env bash
# Build the ontology pages that https://w3id.org/cosmo-onto redirects to,
# and copy them into the personal website under cosmoonto/ontology/.
#
#   publish/build_site.sh            # build and copy into $SITE_REPO
#   publish/build_site.sh --out DIR  # only build into DIR
#
# Layout written (one folder per released version, plus the current one):
#   cosmoonto/ontology/{index.html,cosmo-onto.ttl,cosmo-onto.owl,cosmo-onto.jsonld}
#   cosmoonto/ontology/<version>/{same four files}
set -euo pipefail

repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
site=${SITE_REPO:-"$HOME/CasasProjects/santiagocasas.github.io"}
out=""
if [[ ${1:-} == --out ]]; then out=$2; fi

# Released versions and the commit holding each one. The current version is
# read from the working tree.
declare -A released=( ["0.3"]="7ba23df" )

ttl="$repo/ontology/cosmo-onto.ttl"
current=$(sed -n 's/.*owl:versionInfo *"\([^"]*\)".*/\1/p' "$ttl" | head -1)

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

render() {  # render SRC_TTL DEST_DIR
  local src=$1 dest=$2
  mkdir -p "$dest"
  cp "$src" "$dest/cosmo-onto.ttl"
  uv run --quiet --no-project --with rdflib python - "$src" "$dest" <<'PY'
import sys
from rdflib import Graph
g = Graph().parse(sys.argv[1])
g.serialize(f"{sys.argv[2]}/cosmo-onto.owl", format="xml")
g.serialize(f"{sys.argv[2]}/cosmo-onto.jsonld", format="json-ld", indent=2)
PY
  uv run --quiet --no-project --with pylode python -m pylode "$src" \
    -o "$dest/index.html" -p ontpub -c true
}

render "$ttl" "$work/ontology"
render "$ttl" "$work/ontology/$current"
for v in "${!released[@]}"; do
  [[ $v == "$current" ]] && continue
  git -C "$repo" show "${released[$v]}:ontology/cosmo-onto.ttl" > "$work/old-$v.ttl"
  render "$work/old-$v.ttl" "$work/ontology/$v"
done

if [[ -n $out ]]; then
  mkdir -p "$out" && cp -r "$work/ontology/." "$out/"
  echo "Built CosmoOnto $current into $out"
  exit 0
fi

if [[ ! -e "$site/.git" || ! -f "$site/_config.yml" ]]; then
  echo "Website checkout not found at $site; set SITE_REPO or use --out." >&2
  exit 1
fi
mkdir -p "$site/cosmoonto/ontology"
cp -r "$work/ontology/." "$site/cosmoonto/ontology/"
echo "Copied CosmoOnto $current into $site/cosmoonto/ontology/ (commit and push there)"
