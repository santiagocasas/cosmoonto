#!/usr/bin/env python3
"""CosmoOnto natural-language query interface.

Translates natural-language questions into SPARQL queries using a deterministic
template library, executes them against the CosmoOnto KG, and prints a Markdown
result table.

Usage:
    python nlq/ask.py "what constraints are on S8?"
    python nlq/ask.py "tensions over 2 sigma"
    python nlq/ask.py "which experiments constrain w0"
    python nlq/ask.py --list-intents
    python nlq/ask.py --backend llm "any query"

See docs/ROADMAP.md (Capability C) for the full design specification.
"""

# TODO: implement this script.
#
# Implementation notes (from ROADMAP.md):
#
#   1. Load nlq/templates.yaml (intent list) and nlq/aliases.yaml (param aliases).
#
#   2. If --list-intents: print each intent's slug + description and exit.
#
#   3. Parse the user's query string (sys.argv[1] or --query flag):
#      a. Lowercase and tokenize.
#      b. Match against the 'keywords' list of each intent:
#           - Replace {param}/{sigma}/{constraint} slots with regex wildcards.
#           - Longest keyword match wins (tie-break: first in file order).
#      c. Extract slot values from the matched keyword pattern (named regex groups).
#      d. Resolve {param} slots through nlq/aliases.yaml → full KG URI.
#      e. Apply defaults for optional slots (e.g. sigma defaults to 2.0).
#
#   4. Fill the template's 'sparql' string:
#        sparql = template["sparql"].format(**filled_slots)
#
#   5. Load the target graph via the same loader as kg/run_queries.py.
#      (Import ROOT path resolution from kg/run_queries.py or replicate it.)
#
#   6. Execute the SPARQL via rdflib. If the query parses but returns 0 rows,
#      print "No results." instead of an empty table.
#
#   7. Print a Markdown table to stdout.
#
#   8. If --backend llm: delegate step 4 to nlq/backends.LLMBackend.translate()
#      and skip steps 3a-3d.
#
# ERROR HANDLING:
#   - No intent matched: print "Could not match your question to a known query template."
#     and suggest running --list-intents.
#   - Unknown param alias: print the list of known aliases from aliases.yaml.
#   - SPARQL parse error: print the error and the generated SPARQL for debugging.

import argparse
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query", nargs="?", help="Natural-language question to answer.")
    parser.add_argument("--list-intents", action="store_true",
                        help="List available query intents and exit.")
    parser.add_argument("--backend", choices=["template", "llm"], default="template",
                        help="Translation backend (default: template).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.list_intents:
        # TODO: load templates.yaml and print intent slugs + descriptions.
        raise NotImplementedError("--list-intents not yet implemented.")

    if not args.query:
        print("Usage: python nlq/ask.py \"your question here\"", file=sys.stderr)
        return 1

    raise NotImplementedError(
        "nlq/ask.py is a scaffold stub. See docs/ROADMAP.md Capability C for "
        "implementation instructions."
    )


if __name__ == "__main__":
    sys.exit(main())
