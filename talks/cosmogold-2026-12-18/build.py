"""Generate the initial SlideHouse deck. Protect subsequent edits by default."""
from collections import Counter, defaultdict
from decimal import Decimal
from html import escape
from pathlib import Path
import argparse
import gzip
import json

from rdflib import Graph
from munster import Blocks, build, INK, ACCENT, MUTED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PLA = ROOT / "kg/pla"
DECK = HERE / "slides_planck-2026-12-18"
OUT = DECK / "index.html"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--replace", action="store_true", help="Discard hand edits to the deck")
args = parser.parse_args()
if OUT.exists() and not args.replace:
    parser.error("Back up SlideHouse edits first, then use --replace")

graph = Graph().parse(PLA/"results/baseline.ttl")
matches = list(graph.query((PLA/"page27.rq").read_text()))
routes = Counter((bool(r.postBAO), bool(r.postLens)) for r in matches)
assert routes == {(True, False):4, (False, True):4, (True, True):6, (False, False):3}
with gzip.open(PLA/"results/tables.jsonl.gz") as f:
    tables = {t["page"]: t for t in map(json.loads, f)}


def h(page):
    return next(r["limits68"] for r in tables[page]["rows"] if r.get("symbol") == "H0")


def grid_image():
    """One mark per published heading, grouped by model in PDF order."""
    groups = defaultdict(list)
    for t in tables.values():
        model = t["primary"].split(" plikHM")[0]
        groups[model].append(t)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="398" viewBox="0 0 760 398">']
    for i,(name,group) in enumerate(groups.items()):
        y = 22*i
        label = name.removeprefix("base ").replace(" ", " + ")
        svg.append(f'<text x="0" y="{y+16}" font-size="16" font-family="DejaVu Sans Mono" fill="{INK}">{label}</text>')
        for j,t in enumerate(group):
            fill = ACCENT if not t["post"] else teal if "zre6p5" not in t["post"] else rust
            svg.append(f'<rect x="{190+14*j}" y="{y+2}" width="11" height="16" rx="2" fill="{fill}"/>')
    (DECK/"img/grid.svg").write_text("".join(svg)+"</svg>")


def value(page):
    l = h(page)
    if "error" in l:
        return f'{l["value"]} ± {l["error"]}'
    return f'{l["value"]} +{l["plus"]} / −{l["minus"]}'


teal, rust, pale, mint = "#006D65", "#A44018", "#EAF2FA", "#E1F4F0"
paper = "Planck 2018 · Cosmological Parameter Tables · 68% v2"
units = "H₀  [km s⁻¹ Mpc⁻¹]"
sections, notes = [], []


def txt(x,y,w,size,label,color=INK,align="left"):
    b.text(label,x,y,w,size,color,align)


def mono(s):
    return f'<span style="font-family:DejaVu Sans Mono,monospace">{s}</span>'


def start(title,topic,source,note,time):
    global b
    i = len(notes)+1
    sid = f"cg{i:02}"
    b = Blocks(sid)
    sections.append((sid,title,b,note))
    notes.append(f"## {i:02} · {title} ({time})\n\n{note}\n\n*{source}*\n")
    b.rect(0,0,1280,8,ACCENT)
    txt(60,34,1120,17,f"<b>{topic.upper()}</b>",teal)
    txt(60,72,1170,40,f"<b>{title}</b>",ACCENT)
    b.rect(60,652,1160,2,"#D8E2ED")
    txt(60,668,1070,15,source,MUTED)
    txt(1130,666,90,17,f"<b>{i:02}</b>",ACCENT,"right")


def band(message,color=teal):
    b.rect(60,550,1160,78,mint if color==teal else pale)
    txt(83,571,1114,25,f"<b>{message}</b>",color)


def row(y,values,widths,bold=False,size=24,accent=-1):
    x=62
    for k,(label,w) in enumerate(zip(values,widths,strict=True)):
        text=f"<b>{label}</b>" if bold or k==accent else str(label)
        txt(x+9,y,w-12,size,text,ACCENT if bold else teal if k==accent else INK)
        x+=w


def box(x,y,w,label,detail,fill=pale):
    b.rect(x,y,w,116,fill)
    txt(x+17,y+17,w-32,25,f"<b>{label}</b>",teal if fill==mint else ACCENT)
    txt(x+17,y+65,w-32,20,detail)


start("Towards the Ontology of Cosmology","CosmoGold 2026    /    IAP Paris    /    18 December",
      "Santiago Casas   ·   TTK, RWTH Aachen University   ·   New numerical methods for cosmology",
      "Put the chain name on screen before introducing the software. Ask: if I ask you for Planck plus BAO, would you ask me where I put the word post? Give people a moment. We already have a remarkably good language for specifying analyses. What would it take to ask questions in that language across releases?", "0:45")
txt(61,131,1160,28,"Making parameter inference and tensions machine-actionable",MUTED)
txt(62,247,1160,22,"PLANCK LEGACY ARCHIVE   /   2018   /   p. 27",teal)
txt(60,299,1170,36,mono('base_plikHM_TTTEEE_lowl_lowE_lensing_<b style="color:#006d65">post_BAO</b>'))
b.rect(61,375,84,6,teal)
txt(60,415,1170,39,"<b>What does the word “post” buy us?</b>")
txt(61,552,1150,25,"Santiago Casas   ·   RWTH Aachen University",ACCENT)

start("Which one is “Planck + lensing + BAO”?","01    /    The archive",paper+"   ·   pp. 27, 106, 261",
      "All three. These are real headings, with the shared CMB prefix factored out. Read the tags left to right. In the first row BAO comes after sampling. In the second both are sampled. In the third lensing comes last. The models differ too. These are not controlled reruns of one model. How would we retrieve the whole family without losing those distinctions?", "1:00")
txt(62,162,1160,26,"All three use "+mono("plikHM_TTTEEE_lowl_lowE")+". What follows?")
width=[150,280,365,355]
row(246,["PDF","Model tag","In the sample","After sampling"],width,True,21)
for j,(p,m,main,post) in enumerate([(27,"base","lensing","BAO"),(106,"base_mnu","lensing  BAO","—"),(261,"base_omegak","BAO","lensing")]):
    y=300+j*75
    b.rect(60,y-10,1160,2,pale)
    row(y,[f"p. {p}",mono(m),mono(main),mono(post)],width,accent=3)
band("The final data tags match. The model and the sampling history differ.")

start("Planck already has a language","02    /    From convention to ontology",
      "ESA · Planck Legacy Archive, Cosmological Parameters, rev. 14657   ·   CosmoMC batch3/BAO.ini",
      "Credit the Planck and CosmoMC teams. Start with the archive’s own 2018 vocabulary. Twenty short names are a glossary. A taxonomy groups BAO measurements as distance probes. For inference I also need the relationship between the tag, likelihoods, observations and release. BAO in the 2015 grid used DR11; in 2018 the BOSS component is DR12. The tag is stable; its referent changes.", "1:00")
for i,(k,title,detail) in enumerate([
    ("Glossary","BAO","Baryon acoustic oscillations"),
    ("Taxonomy","BAO → distance probes","Classify the observable"),
    ("Ontology","BAO → three likelihoods","BOSS DR12 consensus, MGS, 6dFGS")]):
    y=162+120*i
    b.rect(60,y,12,91,[ACCENT,teal,rust][i])
    txt(96,y+24,245,26,f"<b>{k}</b>",ACCENT)
    txt(345,y+21,440,27,f"<b>{title}</b>")
    txt(789,y+25,431,21,detail,MUTED)
band("Ask which BOSS release a chain used, even when its name only says BAO.")

start("A constraint belongs to an analysis","03    /    CosmoOnto",paper+"   ·   p. 27, §2.18, H₀ row   ·   arrows show relationships",
      "Start at the number and follow its provenance. A constraint has a parameter, statistic and interval. The inference process assumes a model and uses likelihoods, priors and data products. These are typed links, not a string search. We retain the paper coordinate. The graph records what was reported, not a rerun of the posterior.", "1:05")
box(60,168,325,"H₀ constraint",value(27)+"  ·  68%",mint)
box(482,168,310,"Inference run","Planck 2018  ·  p. 27")
box(892,168,328,"Model","Flat ΛCDM")
for x in [393,800]: txt(x,196,83,39,"→",ACCENT,"center")
txt(365,293,540,23,"↓   uses this data combination",ACCENT,"center")
b.rect(60,350,1160,153,pale)
txt(83,370,700,22,"<b>Sampled likelihoods</b>",ACCENT)
txt(83,419,690,25,"Plik TTTEEE + Commander + SimAll + lensing")
txt(790,370,398,22,"<b>Added by reweighting</b>",teal)
txt(790,419,398,25,"DR12 + MGS + 6dFGS")
band("Trace the value back to a page, a model and the role of each input.")

start("How many analyses are in the table?","04    /    Reconstructing the grid",
      paper+"   ·   pp. 10–341   ·   counts from published headings, not chain files",
      "Each page is a table. Split at post. Every one of the 260 post-processed headings has a corresponding source heading in this PDF. There are 72 distinct primary headings, not 72 statistically independent experiments. Restrict the claim to this baseline PDF, not all Planck products. The many-to-one relation is useful for finding matched comparisons.", "0:55")
grid_image()
b.image("img/grid.svg",60,143,745,390,"One square per table grouped by model")
txt(846,145,366,48,"<b>332 tables</b>",ACCENT)
txt(848,219,355,23,"18 model configurations")
for j,(n,label,color) in enumerate([(72,"primary",ACCENT),(98,"reweighted only",teal),(162,"include a filter",rust)]):
    y=300+j*58
    b.rect(850,y+5,23,23,color)
    txt(887,y,320,23,f"<b>{n}</b> {label}",color)
txt(848,478,365,18,"One square per published table",MUTED)
band("Every one of the 260 post-processed tables links to a primary heading.")

start("The word “post” hides two operations","05    /    Provenance",paper+"   ·   pp. 26, 27, 30, 31   ·   CosmoMC zre_importance.filter",
      "The same primary heading has several descendants. A likelihood changes weights. A hard cut keeps samples above a threshold. A cut can be written as zero–one weighting, but it does not add a new observation. The grid applies zrei ≥ 6.5; the archive uses the shorthand greater than 6.5. Of 260 descendants, 66 have just the cut, 96 have both and 98 have only a reweighting step.", "1:00")
width=[135,355,360,300]
row(170,["Page","Suffix","Operation",units],width,True,21)
for i,(p,end,operation) in enumerate([(26,"—","Primary"),(27,"BAO","Reweight"),(30,"zre6p5","Filter"),(31,"BAO_zre6p5","Reweight + filter")]):
    y=234+70*i
    row(y,[str(p),mono(end),operation,value(p)],width,accent=2)
band("162 tables include a redshift cut. A prior can look like a dataset tag.")

start("One query finds four routes","06    /    Query the graph",
      "CosmoOnto · kg/pla/page27.rq   ·   exact component-set equality, including explicit priors",
      "Take page 27 as the reference. Require no missing component and no extra component. Then restore stage information. This finds 17 model configurations, but only four put lensing in the primary fit and add just BAO later. These route counts are a feature of this grid. We cannot measure an algorithmic effect by comparing different models.", "1:05")
txt(61,151,1150,25,"Match the final components of p. 27, then ask when each entered.")
for j,(lab,key) in enumerate([("Both in the primary fit",(False,False)),("Add BAO afterwards",(True,False)),("Add lensing afterwards",(False,True)),("Add both afterwards",(True,True))]):
    y=225+j*72
    color=teal if j==1 else ACCENT
    txt(63,y,390,24,f"<b>{lab}</b>" if j==1 else lab,color)
    for k in range(routes[key]): b.rect(475+83*k,y,72,36,color)
    txt(1005,y-3,175,25,f"<b>{routes[key]}</b> models",color)
band("17 matching models   →   4 with the same BAO update as flat ΛCDM")

start("How far does BAO move H₀?","07    /    Four matched updates",
      paper+"   ·   pp. 26–27, 62–63, 282–283, 246–247   ·   central values, km s⁻¹ Mpc⁻¹",
      "For each model compare a primary chain to its own BAO reweighting. In flat ΛCDM the central value increases by 0.30. With the phenomenological lensing smoothing amplitude free it hardly moves, although the uncertainty shrinks from 0.70 to 0.49. A lensing reconstruction likelihood is present in all four. This is not a detection of a dependence on A lens. These are rounded, correlated summaries, not significances.", "1:25")
txt(60,148,1160,23,"Plik TTTEEE + low-ℓ T and E + lensing   →   reweight by the 2018 BAO bundle",MUTED)
width=[315,285,270,265]
row(218,["Model","Primary H₀","With BAO","ΔH₀"],width,True,21)
pairs={int(r.page):int(r.parentPage) for r in matches if r.postBAO and not r.postLens}
for i,(p,label) in enumerate([(27,"Flat ΛCDM"),(63,"+ A<sub>L</sub> (smoothing)"),(283,"+ r"),(247,"+ running + r")]):
    parent=pairs[p]
    diff=Decimal(h(p)["value"])-Decimal(h(parent)["value"])
    y=275+i*65
    if i==1: b.rect(60,y-10,1160,55,mint)
    row(y,[label,value(parent),value(p),f"{diff:+.2f}".replace("-","−")],width,accent=3)
    b.rect(1060,y-3,2,38,MUTED)
    b.rect(1060+min(0,int(diff*440)),y+8,max(3,abs(int(diff*440))),16,teal if diff>0 else rust)
band("With A<sub>L</sub> free, the interval narrows even as the central value barely moves.")

start("Which comparison is missing?","08    /    Querying an absence",
      paper+"   ·   ΩK free, pp. 268 and 261   ·   all rows also use Plik TTTEEE + lowl + lowE",
      "Why is curvature absent from the previous slide? Page 268 has lensing in the primary run. Page 261 reaches the desired final data with the opposite operation: BAO in the fit, then post lensing. The two published summaries can still be compared, but one is not the BAO reweighting of the other. The gap is relative to the question and this PDF. Never infer that a chain cannot exist elsewhere.", "1:00")
txt(61,152,1150,27,"Allow curvature. Request the same parent → BAO update.")
box(60,235,520,"p. 268   ·   lensing in fit",value(268),pale)
box(687,235,531,"lensing → post BAO","No such heading in this PDF", "#FAEEE6")
txt(583,261,100,44,"→",rust,"center")
box(60,385,520,"p. 260   ·   BAO in fit",value(260),pale)
box(687,385,531,"p. 261   ·   post lensing",value(261),mint)
txt(583,410,100,44,"→",teal,"center")
band("The endpoint exists. The requested update path is absent.")

start("Across papers, even the baseline moves","09    /    A cross-release example",
      "DESI 2024 VI · arXiv:2404.03002, main + CamSpec appendix   /   DESI DR2 · arXiv:2503.14738v3, Table V",
      "Now leave the Planck archive. How much did DESI DR2 move H0 in flat ΛCDM with CMB? Using the main results gives +0.20. Retrieving the CamSpec alternative from the DR1 appendix gives +0.44 instead. The Planck and ACT lensing implementation also changed. Neither comparison isolates BAO. The ontology tells us what to hold fixed and which differences remain.", "1:05")
txt(61,161,1160,27,"DESI BAO + CMB, flat ΛCDM    ·    "+units)
width=[327,300,306,213]
row(248,["Selection","DR1","DR2","ΔH₀"],width,True,22)
for j,(label,first,like,delta) in enumerate([("Main results","67.97 ± 0.38","Plik","+0.20"),("Match family","67.73 ± 0.36","CamSpec · appendix","+0.44")]):
    y=311+112*j
    row(y,[label,first,"68.17 ± 0.28",delta],width,accent=3,size=26)
    txt(398,y+42,300,19,like,MUTED)
    txt(698,y+42,300,19,"CamSpec",MUTED)
band("Lensing code also changed. Neither difference isolates the BAO release.")

start("When is a tension calculation justified?","10    /    Shared observations",
      "Planck 2018 VI · Table 2   /   DESI DR2 · Table V   /   illustrative Gaussian calculation only",
      "A naive comparison of 67.36 and 68.17 gives 1.33 if we set the covariance to zero. But both inferences use Planck observations. Different likelihoods and release identifiers can mask the overlap. In a Gaussian approximation we need the covariance of the estimates. An overlap edge is a reason to investigate, not an estimate of covariance. Even no recorded overlap is not evidence of independence.", "1:00")
box(60,157,550,"Planck 2018   ·   Plik PR3","67.36 ± 0.54   ·   CMB + lensing")
box(665,157,555,"DESI DR2   ·   CamSpec PR4","68.17 ± 0.28   ·   BAO + CMB")
txt(60,310,1160,33,"<b>Var(ΔH₀) = Var(H₁) + Var(H₂) − 2 Cov(H₁, H₂)</b>",ACCENT,"center")
txt(60,403,1160,28,"Assume zero covariance:   <b>1.33 σ</b>     ·     Shared Planck observations:   <b>review</b>",rust,"center")
band("The graph can flag a covariance question. It cannot supply the covariance.")

start("What would we publish with a chain?","11    /    RO-Crate   ·   Joint weak lensing and 21 cm intensity mapping",
      "CosmoOnto · ro-crate-metadata.json · #joint-lss-inference-run   /   illustrative files, no survey result",
      "Switch from reconstructing Planck to producing a record at run time. This is the joint weak-lensing and 21 cm intensity-mapping demo from the abstract. Its survey products and outputs are placeholders. Ask which prior file produced an S8 result. The JSON-LD CreateAction connects both input summaries, the CLASS configuration, priors and sampler to the outputs. RO-Crate packages the files and identifiers; CosmoOnto supplies the domain relations. The same record could also point to a parent chain.", "1:00")
box(60,165,350,"Euclid weak lensing","Shear correlations")
box(60,318,350,"SKAO 21 cm IM","H I power spectrum")
txt(415,262,68,42,"→",ACCENT,"center")
b.rect(490,165,356,269,pale)
txt(510,186,320,27,"<b>Joint inference</b>",ACCENT)
txt(510,247,321,22,"Flat ΛCDM · CLASS<br>Gaussian likelihood<br>MCMC settings")
txt(510,373,320,22,mono("config/priors.yaml"),teal)
txt(850,262,68,42,"→",ACCENT,"center")
box(924,165,296,"Samples","chains.hdf5",mint)
box(924,318,296,"Constraints","Ωm  ·  σ₈  ·  S₈",mint)
txt(61,472,1160,23,"Demo with placeholder data   ·   one JSON-LD record links inputs, settings and outputs.",MUTED)
band("Starting from S₈, which prior file and which two inputs produced it?")

start("Which parts can we automate today?","12    /    A working prototype",
      "CosmoOnto · 2018 baseline tables only   /   SHACL structure checks   /   local, reproducible queries",
      "The values are read deterministically from the PDF layout, not generated by a language model. We keep raw tokens and bounding boxes. Only eight explicitly mapped symbols enter this numerical projection. Eight H0 lower limits are separate, not Gaussian points. Agents can suggest symbol mappings or missing provenance; a human must evaluate the science. Shapes check structure; they cannot establish scientific independence.", "0:55")
for i,(n,title,caption) in enumerate([("31,807","table rows","including nuisance terms"),("2,336","two-sided intervals","eight selected parameters"),("8","H₀ lower limits","kept outside σ calculations")]):
    x=60+392*i
    txt(x,173,375,65,f"<b>{n}</b>",ACCENT)
    txt(x,275,380,26,f"<b>{title}</b>")
    txt(x,324,385,20,caption,MUTED)
txt(60,423,1160,27,"A parser reads cells. An agent proposes labels. A scientist checks the match.")
band("A valid graph can still encode a wrong scientific assumption.")

start("What should travel with a number?","13    /    Takeaway",
      "Santiago Casas   ·   CosmoGold 2026   ·   IAP Paris   ·   18 December",
      "Return to the first question. The word post told us how to find four matched updates and one missing path. My request: when you publish a constraint, also publish its parent and what changed. Which relation would your pipeline need that our record misses? The QR is the separate public H0 literature explorer, not the new local Planck grid.", "0:45")
txt(62,161,800,31,mono("…_lensing_<b>post_BAO</b>"),teal)
for i,line in enumerate(["Which observations entered?","Which assumptions were fixed?","Which earlier result did we update?"]):
    txt(62,260+74*i,825,30,"<b>"+line+"</b>")
b.image("img/explorer-qr.png",913,162,246,246,"Public H0 literature explorer")
txt(850,425,370,21,"H₀ literature explorer",ACCENT,"center")
txt(840,465,390,16,"santicasas.space/cosmoonto/H0graph/",MUTED,"center")
band("Publish the parent analysis and the change alongside the constraint.")

start("All 17 models at the same endpoint","Backup    /    Parameter dependence",paper+"   ·   H₀ in km s⁻¹ Mpc⁻¹   ·   common final components; correlated results",
      "Each point is a published summary with its 68% interval. The graph query selects by final components, without matching the workflow. The rows have different models and priors. Do not average them.", "Q&A")
for tick in range(62,73,2):
    x=395+(tick-62)*51
    b.rect(x,153,1,440,"#D7E1EC")
    txt(x-26,596,52,16,str(tick),MUTED,"center")
for j,r in enumerate(matches):
    n=int(r.page)
    limits=h(n)
    x=395+(float(limits["value"])-62)*51
    lo=float(limits.get("error",limits.get("minus")))*51
    hi=float(limits.get("error",limits.get("plus")))*51
    y=148+j*26
    txt(62,y,321,17,mono(str(r.model)))
    b.rect(round(x-lo),y+11,round(lo+hi),3,ACCENT)
    b.rect(round(x)-5,y+7,10,10,teal)
    txt(955,y,272,17,value(n)+"   ·   p. "+str(n))

start("One tag, two lensing likelihoods","Backup    /    Disambiguation",
      "ESA · Cosmological Parameters, 2018 notes   /   CosmoMC settings_planck_2018.py",
      "These are grid examples, not both in the baseline PDF. The distinction is conditional on the presence of CMB spectra; check the configuration for unusual combinations. The lensing reconstruction is not an independent second measurement merely because the likelihood changes.", "Q&A")
for j,(name,config,meaning) in enumerate([
    ("base_plikHM_TTTEEE_lowl_lowE_lensing","lensing.ini","Joint fit with CMB spectra"),
    ("base_lensing_lenspriors_theta","lensonly.ini","Marginalised over theory CMB spectra")]):
    y=181+173*j
    txt(62,y,1150,29,mono(name),ACCENT)
    txt(62,y+61,1150,26,f"<b>{config}</b>   ·   {meaning}")
band("Same reconstruction, different likelihood treatment.")

start("What exactly was matched?","Backup    /    Reproducibility",
      "kg/pla/page27.rq   ·   kg/pla/results/baseline.ttl   ·   the published baseline PDF defines the search space",
      "The executable query uses two NOT EXISTS clauses to implement set equality. Then it checks membership in the post stage. Seven likelihoods: Plik, Commander, SimAll, lensing, BOSS DR12, MGS, 6dFGS. This does not resolve implicit model priors or estimate the effective sample size after reweighting.", "Q&A")
for j,(key,detail) in enumerate([("Reference","All seven likelihood components on p. 27"),("Set equality","No extra component; no missing component"),("Stage","BAO added later; lensing already sampled"),("Parent","Remove the post suffix and require its published table")]):
    row(175+84*j,[key,detail],[300,855],accent=0,size=24)
band("Unreported assumptions stay unknown. Equality applies to encoded components.")

start("Where does the evidence stop?","Backup    /    Source trail",
      "ESA Planck Legacy Archive   ·   CosmoMC 83f00ac   ·   DESI 2024 VI and DESI DR2 cosmology",
      "The baseline PDF is one product of a larger archive. The 16 illustrative configurations are distinct from the 332 documented headings. Detailed overlaps and per-run settings need expert confirmation. Double-check any new mapping before using it for scientific inference.", "Q&A")
for j,(key,detail) in enumerate([("Vocabulary","PLA Cosmological Parameters · revision 14657"),("Numerical source","Baseline_params_table_2018_68pc_v2.pdf · 14 May 2019"),("Operations","CosmoMC · settings_planck_2018.py and batch3/BAO.ini"),("DESI comparison","arXiv:2404.03002 · arXiv:2503.14738v3")]):
    row(173+j*83,[key,detail],[310,850],accent=0,size=23)
band("Reconstruction from published tables; posterior samples were not refitted.")

html = [f'<section data-id="{sid}" data-title="{escape(title)}" data-background-color="#FFFFFF">\n'
        +"\n".join(block.out)+f'\n<aside class="notes">{escape(note)}</aside></section>'
        for sid,title,block,note in sections]
OUT.write_text(build(html))
(HERE/"planck-notes.md").write_text("# CosmoGold · 15 minutes + questions\n\n"+"\n".join(notes))
print(len(html),"slides:",OUT)
