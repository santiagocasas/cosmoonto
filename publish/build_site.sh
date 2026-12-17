#!/usr/bin/env bash
# Build the ontology pages that https://w3id.org/cosmo-onto redirects to,
# into the local Pages artifact. The Pages builder supplies its own Python.
#
#   publish/build_site.sh            # build into docs/_site/ontology
#   publish/build_site.sh --out DIR  # only build into DIR
#
# Layout written (one folder per released version, plus the current one):
#   cosmoonto/ontology/{index.html,cosmo-onto.ttl,cosmo-onto.owl,cosmo-onto.jsonld}
#   cosmoonto/ontology/<version>/{same four files}
set -euo pipefail

repo=$(cd -- "$(dirname -- "$0")/.." && pwd)
out="$repo/docs/_site/ontology"
if [[ ${1:-} == --out ]]; then out=$2; shift 2; fi
python=(uv run --quiet --no-project --with 'rdflib>=7,<8' --with pylode==3.6.1 python)
if [[ ${1:-} == --python ]]; then python=("$2"); shift 2; fi
if (( $# )); then echo "Unexpected argument: $1" >&2; exit 2; fi

# Released versions and the commit holding each one. The current version is
# read from the working tree.
declare -A released=( ["0.3"]="7ba23df58197ea88a2448928204e87edc06159c0" )

ttl="$repo/ontology/cosmo-onto.ttl"
current=$(sed -n 's/.*owl:versionInfo *"\([^"]*\)".*/\1/p' "$ttl" | head -1)

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

render() {  # render SRC_TTL DEST_DIR
  local src=$1 dest=$2
  mkdir -p "$dest"
  cp "$src" "$dest/cosmo-onto.ttl"
  "${python[@]}" - "$src" "$dest" <<'PY'
import sys
from rdflib import Graph
g = Graph().parse(sys.argv[1])
g.serialize(f"{sys.argv[2]}/cosmo-onto.owl", format="xml")
g.serialize(f"{sys.argv[2]}/cosmo-onto.jsonld", format="json-ld", indent=2)
PY
  "${python[@]}" -m pylode "$src" \
    -o "$dest/index.html" -p ontpub -c true
}

render "$ttl" "$work/ontology"
mkdir -p "$work/ontology/$current"
cp "$work/ontology/"{index.html,cosmo-onto.ttl,cosmo-onto.owl,cosmo-onto.jsonld} "$work/ontology/$current/"
for v in "${!released[@]}"; do
  [[ $v == "$current" ]] && continue
  git -C "$repo" show "${released[$v]}:ontology/cosmo-onto.ttl" > "$work/old-$v.ttl"
  render "$work/old-$v.ttl" "$work/ontology/$v"
done

mkdir -p "$out"
cp -r "$work/ontology/." "$out/"
echo "Built CosmoOnto $current into $out"
