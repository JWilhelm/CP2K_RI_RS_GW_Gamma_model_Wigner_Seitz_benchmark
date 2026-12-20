"""Markdown table of all test cases in the README: band edges at Γ (VBM, CBM, gap in eV) of every crystal and k mesh
with the current CP2K master and with the pull request. Reads ../results_gaussian_model.txt (lines: system code N VBM
CBM gap) and prints the table; a result that does not exist is printed as "–"."""
import sys

name = {"si": "Si", "si_skewed": "Si, skewed cell", "nacl": "NaCl", "csbr": "CsBr", "cscl": "CsCl",
        "cscl_skewed": "CsCl, skewed cell", "mgo": "MgO", "lif": "LiF", "aln": "AlN", "aln_skewed": "AlN, skewed cell",
        "gan": "GaN", "hbn": "hBN", "srtio3": "SrTiO₃", "tio2_rutile": "TiO₂ (rutile)", "mos2_2h": "MoS₂ (2H)",
        "zno_wurtzite": "ZnO (wurtzite)", "bi2se3": "Bi₂Se₃", "black_p": "black phosphorus",
        "black_p_smear": "black phosphorus, 300 K", "c": "diamond"}
codes = ("current_cp2k_master", "pull_request")

edges = {}
for line in open(f"{sys.path[0]}/../results_gaussian_model.txt"):
    f = line.split()
    if f and not f[0].startswith("#"):
        edges[f[0], f[1], int(f[2])] = [f"{float(x):.3f}" for x in f[3:6]]

print("| Crystal | k mesh | VBM (current CP2K master) | CBM (current CP2K master) | gap (current CP2K master) "
      "| VBM (pull request) | CBM (pull request) | gap (pull request) |")
print("|---|---|---|---|---|---|---|---|")
for system in name:
    meshes = [n for s, c, n in edges if s == system]
    for n in range(min(meshes), max(meshes) + 1):
        cells = [x for c in codes for x in edges.get((system, c, n), ["–"] * 3)]
        print(f"| {name[system]} | {n}×{n}×{n} | " + " | ".join(cells) + " |")
