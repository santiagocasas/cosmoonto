# W4: ontology and graph checks

Ontology: 262 triples.

## Axioms on `cosmo:inTensionWith`

- `rdf:type` owl:ObjectProperty
- `rdf:type` owl:SymmetricProperty
- `rdf:type` owl:TransitiveProperty
- `rdfs:label` "in tension with"
- `rdfs:comment` "Relates constraints or experiments whose reported values are in statistical tension."
- `rdfs:subPropertyOf` cosmo:comparesConstraint
- `owl:propertyChainAxiom` _:n354d4a95335f469d98407e96d03c8bc0b5

## compilation (h0_w0wa.ttl)

- Triples: 2533; after OWL-RL with ontology: 5395
- SHACL before reasoning: conforms
- SHACL after reasoning: conforms

| `inTensionWith` | before | after OWL-RL |
|---|---|---|
| edges | 0 | 0 |
| self | 0 | 0 |
| pairs | 0 | 0 |
| below 2sigma | 0 | 0 |
| no metric | 0 | 0 |
| non constraint nodes | 0 | 0 |

## prototype (prototype-kg.ttl)

- Triples: 192; after OWL-RL with ontology: 1217
- SHACL before reasoning: 68 violations
- SHACL after reasoning: 76 violations

| `inTensionWith` | before | after OWL-RL |
|---|---|---|
| edges | 4 | 9 |
| self | 0 | 3 |
| pairs | 2 | 3 |
| below 2sigma | 0 | 0 |
| no metric | 2 | 3 |
| non constraint nodes | 0 | 0 |

Full SHACL report: `shacl-prototype-kg.txt`

## Reading

Self-tensions and tension edges between pairs whose own metric is below 2 sigma are not
physics; they come from declaring `inTensionWith` transitive and deriving it through the
`comparesConstraint` chain. Tension is not transitive (A vs B and B vs C at 3 sigma says
nothing about A vs C). Fixing this is an open modelling decision, see the swarm README.
