# Γ-point model of periodic RI-RS G₀W₀ in CP2K: parallelepiped vs. Wigner-Seitz cell

This repository contains all inputs, outputs and scripts of the benchmark for the pull request https://github.com/cp2k/cp2k/pull/7104 (https://github.com/cp2k/cp2k/pulls). It tests the band edges at the Γ point of G₀W₀@PBE with k-points (periodic RI-RS G₀W₀ of CP2K) as a function of the k mesh. Two versions of the Γ-point (q → 0) model of the Coulomb interaction are compared: the model of the current CP2K master, which is integrated over the parallelepiped spanned by the reciprocal lattice vectors, and the model of the pull request, which is integrated over the Wigner-Seitz cell of the reciprocal lattice (the first Brillouin zone).

## Test set

- Systems: zinc-blende ZnO and zinc-blende ZnSe, each all-electron (scalar-relativistic X2C, basis sets with separate diffuse and steep functions in `basis/`) and with GTH pseudopotentials.
- k meshes with the Wigner-Seitz model (the pull request): N×N×N with N = 6, 7, ..., 14 for all four systems, 38 runs (ZnO all-electron 11×11×11 and ZnO GTH 6×6×6 were run on both clusters).
- k meshes with the parallelepiped model: ZnO all-electron N = 6, ..., 18 and ZnO GTH N = 6, ..., 22. ZnSe was not run with the parallelepiped model.
- How the set was chosen: all meshes N = 6, ..., 14 of the four systems; nothing was left out.

## Code used

The all-electron runs need the all-electron RI-RS GW of the open pull request cp2k/cp2k#7027, which is not yet in the current CP2K master. All runs of this repository, also the GTH runs, were therefore made with the code of pull request cp2k/cp2k#7027 plus a fix of Σˣ, once without the change of the pull request tested here ("parallelepiped") and once with it ("Wigner-Seitz"). The Wigner-Seitz change is the same code as in the pull request. ZnO with the GTH pseudopotential on 6×6×6 and 7×7×7 was rerun with the current CP2K master and with the final code of the pull request (Noctua 2, `runs_lattices/zno_gth_check/`). Band edges at Γ in eV, VBM / CBM / gap: 6×6×6 current CP2K master 5.054 / 6.898 / 1.844, pull request 5.070 / 6.909 / 1.839; 7×7×7 current CP2K master 4.976 / 6.946 / 1.970, pull request 4.941 / 6.931 / 1.990. The current CP2K master gives the same gap as the parallelepiped runs below. The final pull request differs from the Wigner-Seitz runs below by up to 38 meV in the gap on these small meshes, because it also uses the shortest periodic images of the real-space cells in the Γ-point term of Σˣ; the lattice test further below was made entirely with the final code.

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

## Lattice test: nine crystals, current CP2K master against this pull request

This test compares the current CP2K master and the final code of the pull request directly, both built from the same CP2K source tree, on crystals with different lattices.

- Test set, fixed before the runs: Si, MgO, LiF (fcc), CsCl (simple cubic), AlN, GaN (wurtzite), hexagonal BN (hBN, layered), and Si and AlN once more in a skewed cell of the same lattice (third cell vector a + b + c for Si, c + a for AlN). The skewed cells describe the same crystal, so the band edges must not change.
- k meshes N×N×N with N = 5, 6, ..., 10 for every system, each with the current CP2K master and with the pull request: 9 × 6 × 2 = 108 runs. All runs finished; nothing was left out.
- Settings: G₀W₀@PBE, GTH pseudopotentials, aug-DZVP-MOLOPT-GTH tier 2 basis sets, experimental lattice constants (`runs_lattices/make_inputs.py`), all runs on Noctua 2.

![](fig_lattices_gamma_vs_kmesh_1.png)

![](fig_lattices_gamma_vs_kmesh_2.png)

The figures show the VBM, the CBM and the gap at Γ against N, each relative to the reference energy given on the axis. With the current CP2K master (open circles, dashed) the band edges alternate between even and odd N; with the pull request (filled squares) the alternation is three to five times smaller (except CsCl, see below). Largest change between neighbouring meshes for N = 7, ..., 10 in meV, current CP2K master → pull request:

| System | VBM | CBM | gap |
|---|---|---|---|
| Si | 32 → 7 | 30 → 7 | 2 → 1 |
| Si, skewed cell | 21 → 7 | 22 → 6 | 1 → 1 |
| MgO | 45 → 9 | 35 → 8 | 10 → 2 |
| LiF | 55 → 11 | 30 → 6 | 25 → 5 |
| CsCl | 45 → 46 | 32 → 32 | 13 → 14 |
| AlN | 52 → 14 | 42 → 12 | 10 → 2 |
| AlN, skewed cell | 44 → 13 | 36 → 12 | 8 → 2 |
| GaN | 50 → 16 | 42 → 15 | 9 → 3 |
| hBN | 46 → 15 | 34 → 11 | 12 → 4 |

Skewed cells: with the pull request, Si in the skewed cell agrees with Si in the reduced cell within 3 meV (VBM), 2 meV (CBM) and 1 meV (gap) on all meshes, and AlN within 1 meV. With the current CP2K master the two Si cells differ by up to 33 meV (VBM) and 12 meV (gap), the two AlN cells by up to 11 meV.

CsCl has a simple cubic lattice. There the Wigner-Seitz cell of the k mesh is the same cube as the parallelepiped, so the integration cell of the Γ-point model is the same with and without the pull request; only the use of the shortest periodic images changes, and the results agree within 5 meV (VBM), 3 meV (CBM) and 2 meV (gap). The remaining even/odd alternation of CsCl, and the smaller one left in the other crystals, does not come from the shape of the integration cell.

### Table of all lattice runs

Band edges at Γ in eV.

| System | k mesh | VBM (current CP2K master) | CBM (current CP2K master) | gap (current CP2K master) | VBM (pull request) | CBM (pull request) | gap (pull request) |
|---|---|---|---|---|---|---|---|
| Si | 5×5×5 | 4.944 | 8.129 | 3.185 | 4.909 | 8.096 | 3.187 |
| Si | 6×6×6 | 4.882 | 8.070 | 3.188 | 4.895 | 8.083 | 3.188 |
| Si | 7×7×7 | 4.919 | 8.106 | 3.187 | 4.902 | 8.090 | 3.188 |
| Si | 8×8×8 | 4.887 | 8.076 | 3.189 | 4.895 | 8.083 | 3.188 |
| Si | 9×9×9 | 4.910 | 8.098 | 3.188 | 4.900 | 8.089 | 3.189 |
| Si | 10×10×10 | 4.891 | 8.080 | 3.189 | 4.895 | 8.084 | 3.189 |
| Si, skewed cell | 5×5×5 | 4.911 | 8.108 | 3.197 | 4.912 | 8.098 | 3.186 |
| Si, skewed cell | 6×6×6 | 4.883 | 8.073 | 3.190 | 4.897 | 8.084 | 3.187 |
| Si, skewed cell | 7×7×7 | 4.914 | 8.102 | 3.188 | 4.903 | 8.090 | 3.187 |
| Si, skewed cell | 8×8×8 | 4.893 | 8.080 | 3.187 | 4.896 | 8.084 | 3.188 |
| Si, skewed cell | 9×9×9 | 4.907 | 8.094 | 3.187 | 4.900 | 8.089 | 3.189 |
| Si, skewed cell | 10×10×10 | 4.894 | 8.082 | 3.188 | 4.896 | 8.085 | 3.189 |
| MgO | 5×5×5 | 5.350 | 12.788 | 7.438 | 5.297 | 12.752 | 7.455 |
| MgO | 6×6×6 | 5.263 | 12.721 | 7.458 | 5.280 | 12.739 | 7.459 |
| MgO | 7×7×7 | 5.320 | 12.766 | 7.446 | 5.294 | 12.749 | 7.455 |
| MgO | 8×8×8 | 5.275 | 12.731 | 7.456 | 5.285 | 12.741 | 7.456 |
| MgO | 9×9×9 | 5.309 | 12.758 | 7.449 | 5.293 | 12.747 | 7.454 |
| MgO | 10×10×10 | 5.281 | 12.737 | 7.456 | 5.287 | 12.742 | 7.455 |
| LiF | 5×5×5 | -3.085 | 10.516 | 13.601 | -3.149 | 10.485 | 13.634 |
| LiF | 6×6×6 | -3.188 | 10.464 | 13.652 | -3.165 | 10.478 | 13.643 |
| LiF | 7×7×7 | -3.117 | 10.504 | 13.621 | -3.148 | 10.488 | 13.636 |
| LiF | 8×8×8 | -3.172 | 10.474 | 13.646 | -3.159 | 10.482 | 13.641 |
| LiF | 9×9×9 | -3.130 | 10.497 | 13.627 | -3.149 | 10.487 | 13.636 |
| LiF | 10×10×10 | -3.165 | 10.479 | 13.644 | -3.156 | 10.484 | 13.640 |
| CsCl | 5×5×5 | 0.224 | 7.972 | 7.748 | 0.228 | 7.975 | 7.747 |
| CsCl | 6×6×6 | 0.140 | 7.915 | 7.775 | 0.145 | 7.918 | 7.773 |
| CsCl | 7×7×7 | 0.206 | 7.962 | 7.756 | 0.209 | 7.964 | 7.755 |
| CsCl | 8×8×8 | 0.161 | 7.930 | 7.769 | 0.163 | 7.932 | 7.769 |
| CsCl | 9×9×9 | 0.199 | 7.957 | 7.758 | 0.200 | 7.958 | 7.758 |
| CsCl | 10×10×10 | 0.170 | 7.938 | 7.768 | 0.171 | 7.938 | 7.767 |
| AlN | 5×5×5 | 4.984 | 10.762 | 5.778 | 4.944 | 10.730 | 5.786 |
| AlN | 6×6×6 | 4.885 | 10.683 | 5.798 | 4.918 | 10.710 | 5.792 |
| AlN | 7×7×7 | 4.959 | 10.742 | 5.783 | 4.941 | 10.728 | 5.787 |
| AlN | 8×8×8 | 4.907 | 10.700 | 5.793 | 4.927 | 10.716 | 5.789 |
| AlN | 9×9×9 | 4.951 | 10.735 | 5.784 | 4.940 | 10.727 | 5.787 |
| AlN | 10×10×10 | 4.919 | 10.709 | 5.790 | 4.932 | 10.720 | 5.788 |
| AlN, skewed cell | 5×5×5 | 4.982 | 10.758 | 5.776 | 4.944 | 10.730 | 5.786 |
| AlN, skewed cell | 6×6×6 | 4.896 | 10.690 | 5.794 | 4.918 | 10.709 | 5.791 |
| AlN, skewed cell | 7×7×7 | 4.958 | 10.741 | 5.783 | 4.940 | 10.728 | 5.788 |
| AlN, skewed cell | 8×8×8 | 4.914 | 10.705 | 5.791 | 4.927 | 10.716 | 5.789 |
| AlN, skewed cell | 9×9×9 | 4.950 | 10.734 | 5.784 | 4.940 | 10.727 | 5.787 |
| AlN, skewed cell | 10×10×10 | 4.923 | 10.712 | 5.789 | 4.932 | 10.720 | 5.788 |
| GaN | 5×5×5 | 5.607 | 8.112 | 2.505 | 5.568 | 8.080 | 2.512 |
| GaN | 6×6×6 | 5.509 | 8.033 | 2.524 | 5.539 | 8.058 | 2.519 |
| GaN | 7×7×7 | 5.579 | 8.090 | 2.511 | 5.563 | 8.078 | 2.515 |
| GaN | 8×8×8 | 5.529 | 8.048 | 2.519 | 5.547 | 8.063 | 2.516 |
| GaN | 9×9×9 | 5.571 | 8.081 | 2.510 | 5.560 | 8.073 | 2.513 |
| GaN | 10×10×10 | 5.540 | 8.055 | 2.515 | 5.553 | 8.066 | 2.513 |
| hBN | 5×5×5 | 0.790 | 8.956 | 8.166 | 0.767 | 8.936 | 8.169 |
| hBN | 6×6×6 | 0.680 | 8.896 | 8.216 | 0.713 | 8.919 | 8.206 |
| hBN | 7×7×7 | 0.741 | 8.938 | 8.197 | 0.732 | 8.931 | 8.199 |
| hBN | 8×8×8 | 0.695 | 8.904 | 8.209 | 0.717 | 8.920 | 8.203 |
| hBN | 9×9×9 | 0.730 | 8.931 | 8.201 | 0.718 | 8.922 | 8.204 |
| hBN | 10×10×10 | 0.702 | 8.910 | 8.208 | 0.715 | 8.920 | 8.205 |

## Folder layout

- `runs_this_pull_request/<system>_k<N>[_<cluster>]/`: `gw.inp`, `gw.out` and `bandstructure_SCF_and_G0W0` of the runs with the Wigner-Seitz model (`zno_ae`, `zno_gth`, `znse_ae`, `znse_gth`; `ae` = all-electron).
- `runs_parallelepiped_model/<system>_k<N>/`: the same files of the runs with the parallelepiped model.
- `basis/`: all-electron basis sets.
- `inputs/`: one input template for each of the four systems.
- `scripts/`: Slurm scripts, `gamma_band_edges.sh` (extracts the band edges at Γ from the outputs) and `plot_kmesh.py` (draws the figure).
- `results_this_pull_request.txt`, `results_parallelepiped_model.txt`: for the VBM and the CBM at Γ the PBE eigenvalue, Σᶜ, Σˣ, v_xc, the G₀W₀ energy and the gap of every run.
- `fig_gamma_edges_vs_kmesh.png`, `fig_gamma_edges_vs_kmesh.pdf`: the figure above.
- `runs_lattices/<system>/<master|pr>/k<N>/`: `gw.inp`, `gw.out` and `bandstructure_SCF_and_G0W0` of the lattice test; `runs_lattices/make_inputs.py` writes the inputs from `runs_lattices/gw_template_head.inp`, `runs_lattices/<system>/gw_template.inp` are the resulting templates, `runs_lattices/run_noctua*.sbatch` the Slurm scripts; `runs_lattices/zno_gth_check/` holds the ZnO GTH runs with the current CP2K master and the final pull request.
- `results_lattices.txt`: VBM, CBM and gap at Γ of all 108 lattice runs; `scripts/gamma_band_edges_lattices.sh` extracts them and `scripts/plot_lattices.py` draws `fig_lattices_gamma_vs_kmesh_1` and `_2`.

Cluster paths, user names and accounts in the scripts are replaced by `<run_folder>`, `<user>` and `<project>`.
