"""Γ-point band edges and gap of G₀W₀@PBE vs k mesh N (N x N x N) for nine crystals with GTH pseudopotentials:
current CP2K master (parallelepiped Γ model) vs this pull request (Wigner-Seitz Γ model).
Reads results_lattices.txt (lines: system code N VBM CBM gap, energies in eV, from gamma_band_edges_lattices.sh)."""
import math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

here = sys.path[0] + "/.."
plt.rcParams.update({"font.size": 9, "mathtext.fontset": "dejavusans"})

data = {}
for line in open(f"{here}/results_lattices.txt"):
    f = line.split()
    if not f or f[0].startswith("#"):
        continue
    data.setdefault((f[0], f[1]), {})[int(f[2])] = dict(vbm=float(f[3]), cbm=float(f[4]), gap=float(f[5]))

title = {"si": "Si", "si_skewed": "Si, skewed cell", "mgo": "MgO", "lif": "LiF", "cscl": "CsCl", "aln": "AlN",
         "aln_skewed": "AlN, skewed cell", "gan": "GaN", "hbn": "hBN"}
style = {"master": dict(ls="--", marker="o", mfc="white", color="C3", label="current CP2K master (parallelepiped)"),
         "pr": dict(ls="-", marker="s", color="C0", label="this pull request (Wigner-Seitz cell)")}
quantities = (("vbm", r"$E_\mathrm{VBM}(\Gamma)$"), ("cbm", r"$E_\mathrm{CBM}(\Gamma)$"), ("gap", r"$E_\mathrm{gap}(\Gamma)$"))
figures = {"fig_lattices_gamma_vs_kmesh_1": ("si", "si_skewed", "mgo", "lif", "cscl"),
           "fig_lattices_gamma_vs_kmesh_2": ("aln", "aln_skewed", "gan", "hbn")}

for figname, systems in figures.items():
    fig, axes = plt.subplots(len(systems), 3, figsize=(7.0, 1.75 * len(systems)), squeeze=False)
    for row, sysname in enumerate(systems):
        for col, (key, lab) in enumerate(quantities):
            ax = axes[row, col]
            vals = [v[key] for c in style for v in data.get((sysname, c), {}).values()]
            ref = math.floor(10 * min(vals)) / 10
            for c in style:
                ser = data.get((sysname, c))
                if ser:
                    ns = sorted(ser)
                    ax.plot(ns, [1000 * (ser[n][key] - ref) for n in ns], lw=1, ms=4, **style[c])
            if row == len(systems) - 1:
                ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times N$)")
            ax.set_ylabel(rf"{lab} {'+' if ref < 0 else '$-$'} {abs(ref):.1f} eV (meV)", fontsize=8)
            ax.xaxis.set_major_locator(MultipleLocator(1))
            ax.set_xlim(4.5, 10.5)
            lo, hi = 1000 * (min(vals) - ref), 1000 * (max(vals) - ref)
            span = max(hi - lo, 4.0)
            step, minor = next((st, mi) for lim, st, mi in
                               ((12, 2, 1), (30, 5, 1), (60, 10, 2), (150, 20, 5), (1e9, 50, 10)) if span < lim)
            ax.yaxis.set_major_locator(MultipleLocator(step))
            ax.yaxis.set_minor_locator(MultipleLocator(minor))
            ax.set_ylim(lo - 0.1 * span, hi + 0.5 * span)
            ax.grid(True, which="major", color="0.85", linewidth=0.5)
            ax.grid(True, which="minor", color="0.93", linewidth=0.4)
            ax.set_axisbelow(True)
            ax.text(0.03, 0.95, f"({chr(97 + 3 * row + col)}) {title[sysname]}", transform=ax.transAxes, va="top",
                    fontsize=8)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=2, frameon=True, fancybox=False, edgecolor="black",
               facecolor="white", framealpha=1)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.22 / len(systems)))
    for ext in ("pdf", "png"):
        fig.savefig(f"{here}/{figname}.{ext}", dpi=200)
    print("written", figname, systems)
