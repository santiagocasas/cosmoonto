import json, sys
from rdflib import Graph, RDF, RDFS, OWL, URIRef, Namespace
SKOS=Namespace("http://www.w3.org/2004/02/skos/core#")
src, vis, out = sys.argv[1:4]
g=Graph().parse(src)
C="https://w3id.org/cosmo-onto#"; P="http://www.w3.org/ns/prov#"
def short(u):
    u=str(u); return "cosmo:"+u[len(C):] if u.startswith(C) else ("prov:"+u[len(P):] if u.startswith(P) else ("xsd:"+u.split("#")[1] if u.startswith("http://www.w3.org/2001/XMLSchema#") else u))
def lab(u): return str(g.value(u,RDFS.label) or short(u))
def defn(u): return str(g.value(u,SKOS.definition) or g.value(u,RDFS.comment) or "")
classes=set(g.subjects(RDF.type,OWL.Class))
nodes=[]; edges=[]
for c in sorted(classes):
    ext=not str(c).startswith(C)
    nodes.append(dict(id=str(c),label=lab(c),short=short(c),definition=defn(c),group="prov" if ext else "cosmo",
        alt=[str(a) for a in g.objects(c,SKOS.altLabel)]))
    for sup in g.objects(c,RDFS.subClassOf):
        if sup in classes: edges.append(dict(**{"from":str(c),"to":str(sup)},kind="isa",label="is a"))
props=[]
for p in sorted(set(g.subjects(RDF.type,OWL.ObjectProperty))|set(g.subjects(RDF.type,OWL.DatatypeProperty))):
    if not str(p).startswith(C): continue
    kind="object" if (p,RDF.type,OWL.ObjectProperty) in g else "data"
    d=g.value(p,RDFS.domain); r=g.value(p,RDFS.range)
    chars=[short(t).replace("owl:","") for t in g.objects(p,RDF.type) if t in (OWL.SymmetricProperty,OWL.TransitiveProperty,OWL.IrreflexiveProperty)]
    chars=[str(t).split("#")[1] for t in g.objects(p,RDF.type) if t in (OWL.SymmetricProperty,OWL.TransitiveProperty,OWL.IrreflexiveProperty)]
    dep=(p,OWL.deprecated,None) in g
    props.append(dict(id=str(p),label=lab(p),short=short(p),kind=kind,definition=defn(p),
        domain=short(d) if d else None,range=short(r) if r else None,
        superprop=[short(s) for s in g.objects(p,RDFS.subPropertyOf)],chars=chars,deprecated=dep))
    if kind=="object" and d in classes and r in classes and not dep:
        edges.append(dict(**{"from":str(d),"to":str(r)},kind="prop",label=lab(p),pid=str(p)))
meta=dict(title=str(g.value(URIRef(C),RDFS.label) or "CosmoOnto"),version=str(g.value(URIRef(C),OWL.versionInfo)),
    description=str(g.value(URIRef(C),URIRef("http://purl.org/dc/terms/description")) or ""))
data=json.dumps(dict(nodes=nodes,edges=edges,props=props,meta=meta))
html=open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"template.html")).read().replace("/*VIS*/",open(vis).read()).replace("/*DATA*/",data)
open(out,"w").write(html)
print(len(nodes),"classes",sum(e["kind"]=="isa" for e in edges),"isa",sum(e["kind"]=="prop" for e in edges),"prop edges",len(props),"props")
