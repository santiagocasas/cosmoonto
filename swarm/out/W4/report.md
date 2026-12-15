# W4: ontology and graph checks

Ontology: 273 triples.

## Axioms on `cosmo:inTensionWith`

- `rdf:type` owl:ObjectProperty
- `rdf:type` owl:SymmetricProperty
- `rdfs:domain` cosmo:ParameterConstraint
- `rdfs:range` cosmo:ParameterConstraint
- `rdfs:label` "in tension with"
- `rdfs:comment` "Relates two parameter constraints whose computed tension metric reaches a declared threshold. Never asserted by hand: it is derived by the rule in kg/rules/in-tension.rq from cosmo:TensionMetric facts, because the threshold is arithmetic that OWL cannot express. Symmetric but deliberately not transitive: A in tension with B and B in tension with C says nothing about A and C."

## compilation (h0_w0wa.ttl)

- Triples: 3566; after OWL-RL with ontology: 7184
- SHACL before reasoning: conforms
- SHACL after reasoning: conforms

| `inTensionWith` | before | after OWL-RL | after OWL-RL + 2 sigma rule |
|---|---|---|---|
| edges | 0 | 0 | 96 |
| self | 0 | 0 | 0 |
| pairs | 0 | 0 | 48 |
| below 2sigma | 0 | 0 | 0 |
| no metric | 0 | 0 | 0 |
| non constraint nodes | 0 | 0 | 0 |

## prototype (prototype-kg.ttl)

- Triples: 194; after OWL-RL with ontology: 1245
- SHACL before reasoning: 64 violations
- SHACL after reasoning: 60 violations

| `inTensionWith` | before | after OWL-RL | after OWL-RL + 2 sigma rule |
|---|---|---|---|
| edges | 0 | 0 | 4 |
| self | 0 | 0 | 0 |
| pairs | 0 | 0 | 2 |
| below 2sigma | 0 | 0 | 0 |
| no metric | 0 | 0 | 0 |
| non constraint nodes | 0 | 0 | 0 |

Full SHACL report: `shacl-prototype-kg.txt`

## Reading

OWL-RL alone must add no `inTensionWith` edge: the property is symmetric only, with no
transitivity and no property chain (decision of 11 Dec 2026). Every edge comes from the
declared 2 sigma rule over a computed `TensionMetric`, so 'self', 'below 2sigma' and
'no metric' must all be 0 in the last column.
