"""Γ quasiparticle energies vs k-mesh N (N x N x N) of zinc-blende ZnO (and ZnSe): old parallelepiped Γ model vs
Wigner-Seitz Γ model. Reads results_this_pull_request.txt and results_parallelepiped_model.txt (lines of gamma_band_edges.sh).
ZnO all-electron: only the Otus runs (the AUTO_RI basis on Noctua differs, so the clusters do not share a curve)."""
import math, re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

here = sys.path[0] + "/.."
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif"], "font.size": 9,
                     "mathtext.fontset": "stix"})


def read_series(path):
    """{series: {N: dict(vbm, cbm, sx_vbm, sc_vbm, sx_cbm, sc_cbm, gap)}}"""
    data = {}
    for line in open(path):
        f = line.split()
        if not f:
            continue
        name = f[1] if f[0] in ("noctua", "otus") else f[0] + "_" + f[1]
        if f[0] in ("noctua", "otus"):
            series = re.sub(r"_k\d+$", "", name) + "_ws_" + f[0]
        else:
            series = ("zno_ae" if f[0] == "old_ae" else "zno_gth") + "_pp"
        n = int(re.search(r"k(\d+)", name).group(1))
        v = dict(vbm=float(f[f.index("GW") + 1]), sc_vbm=float(f[f.index("Sc") + 1]), sx_vbm=float(f[f.index("Sx") + 1]))
        rest = f[f.index("|"):]
        v.update(cbm=float(rest[rest.index("GW") + 1]), sc_cbm=float(rest[rest.index("Sc") + 1]),
                 sx_cbm=float(rest[rest.index("Sx") + 1]), gap=float(f[-1]))
        data.setdefault(series, {})[n] = v
    return data


data = read_series(f"{here}/results_parallelepiped_model.txt")
data.update(read_series(f"{here}/results_this_pull_request.txt"))
del data["zno_ae_ws_noctua"]

style = {"_pp": dict(ls="--", marker="o", mfc="white", label="parallelepiped (before)"),
         "_ws_noctua": dict(ls="-", marker="^", label="Wigner-Seitz cell (fix), Noctua"),
         "_ws_otus": dict(ls="-", marker="s", label="Wigner-Seitz cell (fix), Otus")}
colour = {"zno_ae": "C0", "zno_gth": "C3", "znse_ae": "C2", "znse_gth": "C1"}
title = {"zno_ae": "ZnO all-electron", "zno_gth": "ZnO GTH", "znse_ae": "ZnSe all-electron", "znse_gth": "ZnSe GTH"}

systems = [s for s in ("zno_ae", "zno_gth", "znse_ae", "znse_gth") if any(k.startswith(s + "_") for k in data)]
fig, axes = plt.subplots(len(systems), 2, figsize=(7.0, 2.2 * len(systems)), squeeze=False)
for row, sysname in enumerate(systems):
    for col, (key, lab) in enumerate((("vbm", "VBM"), ("cbm", "CBM"))):
        ax = axes[row, col]
        vals = [v[key] for s in style for v in data.get(sysname + s, {}).values()]
        ref = math.floor(10 * min(vals)) / 10
        for s in style:
            ser = data.get(sysname + s)
            if not ser:
                continue
            ns = sorted(ser)
            ax.plot(ns, [1000 * (ser[n][key] - ref) for n in ns], color=colour[sysname], lw=1, ms=4, **style[s])
        ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times N$)")
        ax.set_ylabel(rf"$E_\mathrm{{{lab}}}(\Gamma)-{ref:.1f}$ eV (meV)")
        ax.xaxis.set_major_locator(MultipleLocator(2)); ax.xaxis.set_minor_locator(MultipleLocator(1))
        lo, hi = 1000 * (min(vals) - ref), 1000 * (max(vals) - ref)
        span = max(hi - lo, 4.0)
        step, minor = next((st, mi) for lim, st, mi in ((12, 2, 1), (30, 5, 1), (80, 10, 2), (160, 20, 5), (1e9, 50, 10))
                           if span < lim)
        ax.yaxis.set_major_locator(MultipleLocator(step)); ax.yaxis.set_minor_locator(MultipleLocator(minor))
        ax.set_ylim(lo - 0.1 * span, hi + 0.45 * span)
        ax.grid(True, which="major", color="0.85", linewidth=0.5); ax.grid(True, which="minor", color="0.93", linewidth=0.4)
        ax.set_axisbelow(True)
        ax.text(0.02, 0.97, f"({chr(97 + 2 * row + col)}) {title[sysname]}, {lab}", transform=ax.transAxes, va="top")
        if (row, col) == (1, 1):
            fig.legend(*ax.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1)
fig.tight_layout(rect=(0, 0, 1, 0.97))
fig.savefig(f"{here}/fig_gamma_edges_vs_kmesh.pdf")
print("written", systems)
