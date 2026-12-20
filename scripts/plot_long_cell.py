"""Hartree-Fock VBM of H2 in a 3 x 3 x 24 A cell vs the Gamma-centred N x N x N k mesh: current CP2K master,
first version of the pull request (Gaussian exponent without the supercell bound) and final pull request.
Reads the logs of run_series.sh (columns: code, kN, HF VBM, HF CBM, G0W0 VBM, G0W0 CBM, G0W0 gap in eV)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

d = sys.argv[1]
plt.rcParams.update({"font.size": 8, "mathtext.fontset": "dejavusans"})
style = {"current_cp2k_master": dict(ls="--", marker="o", mfc="white", color="C3", label="current CP2K master"),
         "pull_request_first_version": dict(ls=":", marker="^", mfc="white", color="C2",
                                            label="pull request, first version"),
         "pull_request": dict(ls="-", marker="s", color="C0", label="this pull request")}
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for c, st in style.items():
    rows = [l.split() for l in open(f"{d}/{c}.log") if l.strip()]
    ax.plot([int(r[1][1:]) for r in rows], [float(r[2]) for r in rows], lw=1, ms=3.5, **st)
ax.set_xlabel(r"$k$ mesh $N$ ($N\times N\times N$)")
ax.set_ylabel(r"Hartree-Fock VBM (eV)")
ax.xaxis.set_major_locator(MultipleLocator(1))
ax.yaxis.set_major_locator(MultipleLocator(1))
ax.yaxis.set_minor_locator(MultipleLocator(0.2))
ax.set_ylim(-11, -3)
ax.grid(True, which="major", color="0.85", linewidth=0.5)
ax.grid(True, which="minor", color="0.93", linewidth=0.4)
ax.set_axisbelow(True)
ax.legend(loc="upper right", frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1,
          fontsize=7)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(f"{d}/fig_long_cell_hf_vbm_vs_kmesh.{ext}", dpi=200)
