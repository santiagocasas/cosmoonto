"""Whisker plot of H0 from the compilation, with and without CMB information.

    python docs/talk-draft/make_whisker.py   # writes docs/talk-draft/whisker.png

Draft figure for the talk outline. Reads kg/constraints/h0_w0wa.yaml directly.
An analysis counts as using CMB information if one of its data products is a
CMB product, or if one of its external priors has a CMB origin (theta*).
"""
from __future__ import annotations

import itertools
import math
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import yaml

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
COLORS = {"flat-LCDM": "#2a78d6", "cosmography": "#1baf7a", "EDE": "#eda100"}
NAMES = {"flat-LCDM": "flat ΛCDM", "cosmography": "no model (local)", "EDE": "early dark energy"}
INK, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3de", "#fcfcfb"
CMB_KEYS = ("planck", "act-dr6", "spt3g", "cmb")


def errors(c):
    if "err_stat" in c:
        e = math.sqrt(sum(c.get(k, 0.0) ** 2 for k in ("err_stat", "err_sys", "err_other")))
        return e, e
    return c["err_plus"], c["err_minus"]


def uses_cmb(a) -> bool:
    if any(k in d for d in a["datasets"] for k in CMB_KEYS):
        return True
    return any("CMB" in str(p.get("origin", "")) for p in a.get("external_priors", []))


def n_sigma(a, b):
    (va, ap, am), (vb, bp, bm) = a[1:4], b[1:4]
    return (vb - va) / math.hypot(ap, bm) if va < vb else (va - vb) / math.hypot(am, bp)


def rows(analyses, keep):
    out = []
    for a in analyses:
        for c in a["constraints"]:
            if c["parameter"] == "H0" and c["value"] is not None and keep(a):
                ep, em = errors(c)
                out.append((a["label"], c["value"], ep, em, a["model"]))
    return sorted(out, key=lambda r: r[1])


def panel(ax, data, title):
    for i, (label, v, ep, em, model) in enumerate(data):
        ax.errorbar(v, i, xerr=[[em], [ep]], fmt="o", ms=5, lw=2, color=COLORS[model], capsize=0)
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels([r[0] for r in data], fontsize=8.5, color=INK)
    ax.set_xlim(64, 78.5)
    ax.set_ylim(-0.8, len(data) - 0.2)
    ax.set_xlabel("H$_0$  [km/s/Mpc]", fontsize=9.5, color=MUTED)
    ax.tick_params(axis="x", labelsize=9, colors=MUTED, length=0)
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    worst = max(itertools.combinations(data, 2), key=lambda p: n_sigma(*p))
    ax.set_title(
        f"{title}\n{len(data)} analyses, largest pairwise difference {n_sigma(*worst):.1f}σ",
        fontsize=11, color=INK, loc="left", pad=10,
    )


def main():
    analyses = yaml.safe_load((ROOT / "kg/constraints/h0_w0wa.yaml").read_text())["analyses"]
    everything = rows(analyses, lambda a: True)
    no_cmb = rows(analyses, lambda a: not uses_cmb(a))

    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.4), facecolor=SURFACE,
                             gridspec_kw={"wspace": 0.95, "left": 0.24, "right": 0.985, "top": 0.86, "bottom": 0.14})
    for ax in axes:
        ax.set_facecolor(SURFACE)
    panel(axes[0], everything, "All H$_0$ rows")
    panel(axes[1], no_cmb, "Filter: no CMB data and no CMB-derived prior")
    handles = [plt.Line2D([], [], marker="o", ls="-", lw=2, ms=5, color=c, label=NAMES[m]) for m, c in COLORS.items()]
    fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.01, 0.0), ncol=3, frameon=False,
               fontsize=9, labelcolor=INK, title="Assumed model", title_fontsize=9, alignment="left")
    out = HERE / "whisker.png"
    fig.savefig(out, dpi=200, facecolor=SURFACE)
    print(out, len(everything), len(no_cmb))


if __name__ == "__main__":
    main()
