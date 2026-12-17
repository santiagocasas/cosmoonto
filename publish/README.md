# Publishing CosmoOnto

Three steps, in order. Only the first two are needed for a working permanent IRI.

1. **Host the files.** `publish/build_site.sh` builds the pyLODE page plus
   Turtle, RDF/XML and JSON-LD for the current version and every released one,
   and copies them into the website checkout (`$SITE_REPO`, default
   `~/CasasProjects/santiagocasas.github.io`) under `cosmoonto/ontology/`.
   Commit and push there. Add a version to `released` in the script when you
   bump `owl:versionInfo`.
2. **Register the w3id.org redirect.** Fork https://github.com/perma-id/w3id.org,
   copy `publish/w3id/cosmo-onto/` (both `.htaccess` and `README.md`) to the
   fork's root as `cosmo-onto/`, and open a pull request. The rules were tested
   against Apache with mod_rewrite: the namespace and version IRIs answer 303 by
   `Accept` header (Turtle, RDF/XML, JSON-LD, else HTML), and direct file names
   answer 302.
3. **Ask a terminology service to index it.** `publish/ols-config.yaml` is the
   draft entry (OLS4 and the TIB Terminology Service use the same fields).
   Its `ontology_purl` only works after step 2 is merged.

Checks to run before a release (ROBOT from https://github.com/ontodev/robot/releases):

    java -jar robot.jar validate-profile --input ontology/cosmo-onto.ttl --profile DL
    java -jar robot.jar reason --input ontology/cosmo-onto.ttl --reasoner HermiT
    java -jar robot.jar report --input ontology/cosmo-onto.ttl --fail-on ERROR

ROBOT's `missing_definition` warnings look for the OBO definition property
(IAO:0000115); CosmoOnto uses `skos:definition`, which the service config names.
