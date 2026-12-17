"""Reconcile candidate labels with the Planck 68% v2 glossary (pp. 2–3)."""
import gzip
import hashlib
import json
from pathlib import Path

ARCHIVE = Path(__file__).parent / "results/annotations.jsonl.gz"
# PDF symbol, display label, chain tag, role (or extension tag), baseline.
# Keep graph identifiers stable even where the chain spelling differs.
PARAMETERS = {
    "H0": ("H0", "H₀ (km s⁻¹ Mpc⁻¹)", "H0", "derived", None),
    "omegam": ("Ωm", "Ωm", "omegam", "derived", None),
    "sigma8": ("σ8", "σ₈", "sigma8", "derived", None),
    "omegak": ("ΩK", "ΩK", "omegak", "omegak", "0"),
    "ombh2": ("Ωbh2", "Ωbh²", "omegabh2", "sampled", None),
    "ns": ("ns", "nₛ", "ns", "sampled", None),
    "tau": ("τ", "τ", "tau", "sampled", None),
    "theta_MC": ("100θMC", "100θMC", "theta", "sampled", None),
    "omegach2": ("Ωch2", "Ωch²", "omegach2", "sampled", None),
    "logA": ("ln(1010As)", "ln(10¹⁰ Aₛ)", "logA", "sampled", None),
    "mnu": ("Σmν[eV]", "Σmν (eV)", "mnu", "mnu", "0.06 eV"),
    "meffsterile": ("meﬀν,sterile[eV]", "Sterile effective mass (eV)", "meffsterile", "meffsterile", "0 eV"),
    "nnu": ("Neﬀ", "Nₑff", "nnu", "nnu", "3.046"),
    "w": ("w0", "w₀", "w", "w", "−1"),
    "wa": ("wa", "wₐ", "wa", "wa", "0"),
    "Alens": ("AL", "A_L", "Alens", "Alens", "1"),
    "Aphiphi": ("AφφL", "A_L (φφ)", "Aphiphi", "Aphiphi", "1"),
    "nrun": ("dns/dlnk", "dnₛ/d ln k", "nrun", "nrun", "0"),
    "r": ("r", "r (0.05 Mpc⁻¹)", "r", "r", "0"),
    "r02": ("r0.002", "r (0.002 Mpc⁻¹)", "r02", "derived", None),
    "rBB": ("r0.01", "r (0.01 Mpc⁻¹)", "rBB", "derived", None),
    "r10": ("r10", "Tensor/scalar TT at ℓ = 10", "r10", "derived", None),
    "AT": ("109At", "10⁹ Aₜ", "AT", "derived", None),
    "ctlamp": ("109Ate−2τ", "10⁹ Aₜ exp(−2τ)", "ctlamp", "derived", None),
    "zrei": ("zre", "zᵣₑ", "zrei", "derived", None),
    "S8": ("S8", "S₈", "S8", "derived", None),
    "rdrag": ("rdrag", "r_drag (Mpc)", "rdrag", "derived", None),
}
SYMBOLS = {v[0]: k for k, v in PARAMETERS.items()}
BASE = {tag for _, _, tag, role, _ in PARAMETERS.values() if role == "sampled"}


def digest(table):
    return hashlib.sha256(json.dumps(table, sort_keys=True).encode()).hexdigest()


def consolidate(cache, tables):
    records = []
    for t in tables:
        folder = cache / f"{t['page']:03}"
        worker = json.loads((folder / "table.json").read_text())
        if any(worker[k] != t[k] for k in ("pdf_sha256", "page", "heading", "rows")):
            raise ValueError(f"Worker table mismatch: {folder}")
        candidate = json.loads((folder / "candidate.json").read_text())
        record = dict(page=t["page"], table_hash=digest(t), **candidate)
        audit(t, record)
        records.append(json.dumps(record, ensure_ascii=False, separators=(",", ":")))
    ARCHIVE.write_bytes(gzip.compress(("\n".join(records)+"\n").encode(), mtime=0))


def audit(t, record):
    a = record["answer"]
    ext = t["primary"].split()[1:t["primary"].split().index("plikHM")]
    expected = BASE | set(ext)
    if (record["page"] != t["page"] or record["table_hash"] != digest(t)
            or a["model_extensions"] != ext or a["primary_data"] != t["primary"].split()[1+len(ext):]
            or a["post_tags"] != t["post"].split()
            or set(a["rows"]) != {x["id"] for x in t["rows"]}
            or not set(a["issues"]) <= a["rows"].keys()):
        raise ValueError(f"Stale annotations on p. {t['page']}")
    proposed = []
    rows = []
    for cell in t["rows"]:
        key, symbol = cell["id"], cell.get("symbol")
        tag, role = a["rows"][key]
        if role == "sampled":
            proposed.append(tag)
        param = SYMBOLS.get(symbol)
        check = ""
        if param:
            _, label, actual, rule, _ = PARAMETERS[param]
            correct = "derived" if rule == "derived" else "sampled"
            if correct == "sampled" and actual not in expected:
                raise ValueError(f"Unexpected extension {actual} on p. {t['page']}")
            if (tag, role) != (actual, correct):
                check = f"{label}: {actual} · {correct}"
        elif symbol == "ln(1010At)":
            check = "Derived log amplitude; not the linear AT tag"
        elif symbol == "YP":
            check = "Check yhe vs yheused; count at most one free helium parameter"
        elif role == "sampled" and tag not in expected:
            check = "Outside model basis"
        rows.append([key, " ".join(cell["raw"]), tag, role, check, a["issues"].get(key)])
    return dict(expected=sorted(expected), proposed=proposed, flags=len(a["issues"]), rows=rows)
