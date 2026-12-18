# Γ-point model of periodic RI-RS G₀W₀ in CP2K: parallelepiped vs. Wigner-Seitz cell

This repository contains all inputs, outputs and scripts of the benchmark for the pull request https://github.com/cp2k/cp2k/pull/7104 (https://github.com/cp2k/cp2k/pulls). It tests the band edges at the Γ point of G₀W₀@PBE with k-points (periodic RI-RS G₀W₀ of CP2K) as a function of the k mesh. Two versions of the Γ-point (q → 0) model of the Coulomb interaction are compared: the model of the current CP2K master, which is integrated over the parallelepiped spanned by the reciprocal lattice vectors, and the model of the pull request, which is integrated over the Wigner-Seitz cell of the reciprocal lattice (the first Brillouin zone).

## Test set

- Systems: zinc-blende ZnO and zinc-blende ZnSe, each all-electron (scalar-relativistic X2C, basis sets with separate diffuse and steep functions in `basis/`) and with GTH pseudopotentials.
- k meshes with the Wigner-Seitz model (the pull request): N×N×N with N = 6, 7, ..., 14 for all four systems, 38 runs (ZnO all-electron 11×11×11 and ZnO GTH 6×6×6 were run on both clusters).
- k meshes with the parallelepiped model: ZnO all-electron N = 6, ..., 18 and ZnO GTH N = 6, ..., 22. ZnSe was not run with the parallelepiped model.
- How the set was chosen: all meshes N = 6, ..., 14 of the four systems; nothing was left out.

## Code used

The all-electron runs need the all-electron RI-RS GW of the open pull request cp2k/cp2k#7027, which is not yet in the current CP2K master. All runs of this repository, also the GTH runs, were therefore made with the code of pull request cp2k/cp2k#7027 plus a fix of Σˣ, once without the change of the pull request tested here ("parallelepiped") and once with it ("Wigner-Seitz"). The Wigner-Seitz change is the same code as in the pull request. ZnO with the GTH pseudopotential on 6×6×6 and 7×7×7 is being rerun with the current CP2K master and with the pull request; these jobs are queued and their results will be added here.

## Settings

G₀W₀@PBE, Padé analytic continuation, band edges at Γ: valence band maximum (VBM), conduction band minimum (CBM) and gap in eV. The all-electron runs are scalar-relativistic (X2C). The runs were made on the clusters Noctua 2 and Otus (PC2, Paderborn).

## Result

![](fig_gamma_edges_vs_kmesh.png)

The figure shows the VBM and the CBM at Γ against N for the four systems. With the parallelepiped model (open circles, dashed) the band edges of ZnO alternate between even and odd N up to the largest meshes; with the Wigner-Seitz model (filled symbols) they change smoothly from N = 10 on.

Largest difference between neighbouring meshes for N = 10, ..., 14 in meV, parallelepiped → Wigner-Seitz: ZnO GTH VBM 18 → 3, CBM 21 → 13, gap 9 → 11 (the GTH gap still converges from below, now monotonically); ZnO all-electron VBM 26 → 6, CBM 11 → 4, gap 14 → 5 (with the Otus run on 11×11×11). ZnSe, all-electron and GTH, with the Wigner-Seitz model: VBM ≤ 2 meV, CBM ≤ 5 meV, gap ≤ 3 meV. The converged values agree within a few meV: the ZnO GTH gap on 14×14×14 is 2.09 eV with the Wigner-Seitz model and 2.10 eV with the parallelepiped model.

ZnO all-electron on 11×11×11 with the Wigner-Seitz model was also run on Noctua 2 (VBM 4.993 eV against 4.977 eV on Otus). The automatically generated RI basis (AUTO_RI) on Noctua 2 differs from the one on Otus, so panels (a) and (b) of the figure show only the Otus runs, as do the numbers above; the Noctua 2 run is in the table and in `runs_this_pull_request/`. ZnO GTH on 6×6×6 gives the same values on both clusters.

## Table of all test cases

Band edges at Γ in eV; "–" means not computed. The column "cluster" names the cluster of the Wigner-Seitz run.

| System | k mesh | VBM (parallelepiped) | CBM (parallelepiped) | gap (parallelepiped) | VBM (Wigner-Seitz) | CBM (Wigner-Seitz) | gap (Wigner-Seitz) | cluster |
|---|---|---|---|---|---|---|---|---|
| ZnO all-electron | 6×6×6 | 4.896 | 7.342 | 2.435 | 4.955 | 7.345 | 2.391 | Noctua 2 |
| ZnO all-electron | 7×7×7 | 4.976 | 7.371 | 2.389 | 4.973 | 7.359 | 2.386 | Noctua 2 |
| ZnO all-electron | 8×8×8 | 4.941 | 7.339 | 2.392 | 4.980 | 7.341 | 2.361 | Noctua 2 |
| ZnO all-electron | 9×9×9 | 4.983 | 7.356 | 2.369 | 4.989 | 7.349 | 2.360 | Noctua 2 |
| ZnO all-electron | 10×10×10 | 4.958 | 7.338 | 2.376 | 4.971 | 7.337 | 2.362 | Otus |
| ZnO all-electron | 11×11×11 | 4.984 | 7.349 | 2.362 | 4.993 | 7.344 | 2.352 | Noctua 2 |
| ZnO all-electron | 11×11×11 | 4.984 | 7.349 | 2.362 | 4.977 | 7.341 | 2.363 | Otus |
| ZnO all-electron | 12×12×12 | 4.966 | 7.339 | 2.370 | 4.977 | 7.337 | 2.358 | Otus |
| ZnO all-electron | 13×13×13 | 4.984 | 7.345 | 2.359 | 4.979 | 7.339 | 2.359 | Otus |
| ZnO all-electron | 14×14×14 | 4.970 | 7.338 | 2.366 | 4.978 | 7.337 | 2.357 | Otus |
| ZnO all-electron | 15×15×15 | 4.983 | 7.344 | 2.359 | – | – | – | – |
| ZnO all-electron | 16×16×16 | 4.972 | 7.338 | 2.365 | – | – | – | – |
| ZnO all-electron | 17×17×17 | 4.981 | 7.342 | 2.360 | – | – | – | – |
| ZnO all-electron | 18×18×18 | 4.972 | 7.338 | 2.365 | – | – | – | – |
| ZnO GTH | 6×6×6 | 5.048 | 6.898 | 1.844 | 5.080 | 6.883 | 1.801 | Noctua 2 |
| ZnO GTH | 6×6×6 | 5.048 | 6.898 | 1.844 | 5.080 | 6.883 | 1.801 | Otus |
| ZnO GTH | 7×7×7 | 4.973 | 6.946 | 1.970 | 4.953 | 6.918 | 1.965 | Noctua 2 |
| ZnO GTH | 8×8×8 | 4.872 | 6.930 | 2.058 | 4.891 | 6.922 | 2.031 | Noctua 2 |
| ZnO GTH | 9×9×9 | 4.896 | 6.961 | 2.065 | 4.887 | 6.943 | 2.056 | Noctua 2 |
| ZnO GTH | 10×10×10 | 4.869 | 6.952 | 2.083 | 4.879 | 6.945 | 2.066 | Noctua 2 |
| ZnO GTH | 11×11×11 | 4.887 | 6.973 | 2.086 | 4.881 | 6.958 | 2.077 | Noctua 2 |
| ZnO GTH | 12×12×12 | 4.870 | 6.965 | 2.095 | 4.878 | 6.961 | 2.083 | Noctua 2 |
| ZnO GTH | 13×13×13 | 4.882 | 6.978 | 2.096 | 4.878 | 6.966 | 2.089 | Noctua 2 |
| ZnO GTH | 14×14×14 | 4.870 | 6.970 | 2.100 | 4.876 | 6.967 | 2.091 | Noctua 2 |
| ZnO GTH | 15×15×15 | 4.879 | 6.978 | 2.099 | – | – | – | – |
| ZnO GTH | 16×16×16 | 4.871 | 6.972 | 2.101 | – | – | – | – |
| ZnO GTH | 17×17×17 | 4.878 | 6.978 | 2.101 | – | – | – | – |
| ZnO GTH | 18×18×18 | 4.871 | 6.973 | 2.102 | – | – | – | – |
| ZnO GTH | 19×19×19 | 4.877 | 6.978 | 2.101 | – | – | – | – |
| ZnO GTH | 20×20×20 | 4.872 | 6.974 | 2.102 | – | – | – | – |
| ZnO GTH | 21×21×21 | 4.876 | 6.978 | 2.101 | – | – | – | – |
| ZnO GTH | 22×22×22 | 4.872 | 6.974 | 2.102 | – | – | – | – |
| ZnSe all-electron | 6×6×6 | – | – | – | 5.294 | 7.678 | 2.383 | Noctua 2 |
| ZnSe all-electron | 7×7×7 | – | – | – | 5.298 | 7.689 | 2.391 | Noctua 2 |
| ZnSe all-electron | 8×8×8 | – | – | – | 5.294 | 7.677 | 2.383 | Noctua 2 |
| ZnSe all-electron | 9×9×9 | – | – | – | 5.297 | 7.684 | 2.387 | Noctua 2 |
| ZnSe all-electron | 10×10×10 | – | – | – | 5.294 | 7.678 | 2.384 | Otus |
| ZnSe all-electron | 11×11×11 | – | – | – | 5.295 | 7.683 | 2.387 | Otus |
| ZnSe all-electron | 12×12×12 | – | – | – | 5.294 | 7.681 | 2.387 | Otus |
| ZnSe all-electron | 13×13×13 | – | – | – | 5.294 | 7.683 | 2.389 | Otus |
| ZnSe all-electron | 14×14×14 | – | – | – | 5.293 | 7.682 | 2.389 | Otus |
| ZnSe GTH | 6×6×6 | – | – | – | 3.724 | 5.897 | 2.169 | Noctua 2 |
| ZnSe GTH | 7×7×7 | – | – | – | 3.719 | 5.917 | 2.196 | Noctua 2 |
| ZnSe GTH | 8×8×8 | – | – | – | 3.710 | 5.909 | 2.197 | Noctua 2 |
| ZnSe GTH | 9×9×9 | – | – | – | 3.710 | 5.918 | 2.206 | Noctua 2 |
| ZnSe GTH | 10×10×10 | – | – | – | 3.705 | 5.913 | 2.207 | Noctua 2 |
| ZnSe GTH | 11×11×11 | – | – | – | 3.707 | 5.918 | 2.210 | Noctua 2 |
| ZnSe GTH | 12×12×12 | – | – | – | 3.705 | 5.916 | 2.210 | Noctua 2 |
| ZnSe GTH | 13×13×13 | – | – | – | 3.705 | 5.918 | 2.212 | Noctua 2 |
| ZnSe GTH | 14×14×14 | – | – | – | 3.704 | 5.917 | 2.212 | Noctua 2 |

## Folder layout

- `runs_this_pull_request/<system>_k<N>[_<cluster>]/`: `gw.inp`, `gw.out` and `bandstructure_SCF_and_G0W0` of the runs with the Wigner-Seitz model (`zno_ae`, `zno_gth`, `znse_ae`, `znse_gth`; `ae` = all-electron).
- `runs_parallelepiped_model/<system>_k<N>/`: the same files of the runs with the parallelepiped model.
- `basis/`: all-electron basis sets.
- `inputs/`: one input template for each of the four systems.
- `scripts/`: Slurm scripts, `gamma_band_edges.sh` (extracts the band edges at Γ from the outputs) and `plot_kmesh.py` (draws the figure).
- `results_this_pull_request.txt`, `results_parallelepiped_model.txt`: for the VBM and the CBM at Γ the PBE eigenvalue, Σᶜ, Σˣ, v_xc, the G₀W₀ energy and the gap of every run.
- `fig_gamma_edges_vs_kmesh.png`, `fig_gamma_edges_vs_kmesh.pdf`: the figure above.

Cluster paths, user names and accounts in the scripts are replaced by `<run_folder>`, `<user>` and `<project>`.
