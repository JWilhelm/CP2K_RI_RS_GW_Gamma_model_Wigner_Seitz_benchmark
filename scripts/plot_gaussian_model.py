"""G₀W₀@PBE gap at Γ vs k mesh N (N x N x N) for 19 crystals with GTH pseudopotentials, all run on Otus:
current CP2K master vs this pull request (periodic Gaussian auxiliary function for the Γ-point model).
Reads ../results_gaussian_model.txt (lines: system code N VBM CBM gap, energies in eV, from gamma_gaps.sh)."""
import math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

here = sys.path[0]
plt.rcParams.update({"font.size": 8, "mathtext.fontset": "dejavusans"})

data = {}
for line in open(f"{here}/../results_gaussian_model.txt"):
    f = line.split()
    if f and not f[0].startswith("#"):
        data.setdefault((f[0], f[1]), {})[int(f[2])] = float(f[5])

title = {"si": "Si", "si_skewed": "Si, skewed", "nacl": "NaCl", "csbr": "CsBr", "cscl": "CsCl",
         "cscl_skewed": "CsCl, skewed", "mgo": "MgO", "lif": "LiF", "aln": "AlN", "aln_skewed": "AlN, skewed",
         "gan": "GaN", "hbn": "hBN", "srtio3": "SrTiO$_3$", "tio2_rutile": "TiO$_2$ (rutile)",
         "mos2_2h": "MoS$_2$ (2H)", "zno_wurtzite": "ZnO (wurtzite)", "bi2se3": "Bi$_2$Se$_3$",
         "black_p": "black P", "black_p_smear": "black P, 300 K", "c": "diamond"}
style = {"current_cp2k_master": dict(ls="--", marker="o", mfc="white", color="C3", label="current CP2K master"),
         "pull_request": dict(ls="-", marker="s", color="C0", label="this pull request")}

systems = list(title)
ncol = 4
nrow = math.ceil(len(systems) / ncol)
fig, axes = plt.subplots(nrow, ncol, figsize=(7.0, 1.55 * nrow), squeeze=False)
for i, sysname in enumerate(systems):
    ax = axes[i // ncol, i % ncol]
    vals = [g for c in style for g in data.get((sysname, c), {}).values()]
    if not vals:
        ax.set_visible(False)
        continue
    ref = math.floor(10 * min(vals)) / 10
    nmax = max(n for c in style for n in data.get((sysname, c), {}))
    for c in style:
        ser = data.get((sysname, c))
        if ser:
            ns = sorted(ser)
            ax.plot(ns, [1000 * (ser[n] - ref) for n in ns], lw=1, ms=3, **style[c])
    lo, hi = 1000 * (min(vals) - ref), 1000 * (max(vals) - ref)
    span = max(hi - lo, 4.0)
    step, minor = next((st, mi) for lim, st, mi in
                       ((8, 2, 1), (25, 5, 1), (50, 10, 5), (120, 20, 10), (1e9, 50, 10)) if span < lim)
    ax.yaxis.set_major_locator(MultipleLocator(step))
    ax.yaxis.set_minor_locator(MultipleLocator(minor))
    ax.xaxis.set_major_locator(MultipleLocator(1 if nmax <= 10 else 2))
    ax.xaxis.set_minor_locator(MultipleLocator(1))
    ax.set_xlim(4.5, nmax + 0.5)
    ax.set_ylim(lo - 0.15 * span, hi + 0.6 * span)
    ax.set_ylabel(rf"$E_\mathrm{{gap}}(\Gamma)$ $-$ {ref:.1f} eV (meV)", fontsize=6.5)
    if i // ncol == nrow - 1 or i + ncol >= len(systems):
        ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times N$)", fontsize=7)
    ax.grid(True, which="major", color="0.85", linewidth=0.5)
    ax.grid(True, which="minor", color="0.93", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.text(0.04, 0.95, f"({chr(97 + i)}) {title[sysname]}", transform=ax.transAxes, va="top", fontsize=7)
for j in range(len(systems), nrow * ncol):
    axes[j // ncol, j % ncol].set_visible(False)
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=2, frameon=True, fancybox=False, edgecolor="black",
           facecolor="white", framealpha=1)
fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / nrow))
for ext in ("pdf", "png"):
    fig.savefig(f"{here}/../fig_gaussian_model_gap_vs_kmesh.{ext}", dpi=200)
