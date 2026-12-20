# Γ-point model of periodic RI-RS G₀W₀ in CP2K: periodic Gaussian model

This repository contains all inputs, outputs and scripts of the benchmark for the CP2K pull request https://github.com/cp2k/cp2k/pull/7104. The pull request changes the Γ-point (*q* → 0) correction of periodic RI-RS G₀W₀ with k-points (`&PROPERTIES &BANDSTRUCTURE &GW` with `&RI_RS`). The benchmark tests how the G₀W₀@PBE band edges at the Γ point depend on the k mesh and on the choice of the unit cell, with the current CP2K master and with the pull request.

- Current CP2K master: the model functions of the Coulomb interaction around Γ (4π/*q*² for the exchange self-energy Σˣ, 4π/(***q***ᵀ***Eq***) for the screened interaction *W*) are integrated over the parallelepiped spanned by the reciprocal lattice vectors. The model is then not periodic: the result depends on how the cell is chosen, and the band edges alternate between even and odd k meshes.
- Pull request: the models are multiplied by a Gaussian exp(−*α*|***q*** + ***G***|²) and summed over all reciprocal lattice vectors ***G***, so they are smooth and periodic. Their Brillouin-zone integral equals the integral of the ***G*** = 0 term over all of ***q*** space (closed form with the error function in 3D, quadrature in the plane for 2D slabs). The mesh point ***q*** = 0 enters through a weighted average over the nearest neighbours of Γ. The exponent is *α* = min(1/|***G***_min|², *L*_min²/144) with the shortest reciprocal lattice vector ***G***_min and the shortest vector *L*_min of the supercell of the k mesh.

## Test set

- 19 crystals with GTH pseudopotentials: Si, Si in a skewed cell, NaCl, CsBr, CsCl, CsCl in a skewed cell, MgO, LiF, AlN, AlN in a skewed cell, GaN, hBN, SrTiO₃, TiO₂ (rutile), MoS₂ (2H), ZnO (wurtzite), Bi₂Se₃, black phosphorus and diamond. A skewed cell is another choice of lattice vectors for the same crystal (e.g. ***c***′ = ***a*** + ***b*** + ***c***), for which the band edges must not change.
- k meshes: Γ-centred Monkhorst-Pack meshes *N*×*N*×*N* with *N* = 5, 6, ..., 10 for every crystal, and *N* = 5, ..., 16 for CsCl.
- How the set was chosen: the nine crystals of the earlier test of this pull request (Si, MgO, LiF, CsCl, AlN, GaN, hBN, Si and AlN in a skewed cell) and ten more (NaCl, CsBr, CsCl in a skewed cell, SrTiO₃, TiO₂, MoS₂, ZnO, Bi₂Se₃, black phosphorus, diamond). The set contains fcc, simple cubic, tetragonal, hexagonal, rhombohedral and layered lattices and one crystal with a nearly closed PBE gap (black phosphorus). Every crystal and every mesh was run with both codes. Nothing was left out.
- Not reached: black phosphorus on 9×9×9 with fixed occupations, with both codes. The SCF does not converge there, because the PBE gap nearly closes (0.006 eV on 7×7×7) and the occupations flip between SCF steps. The outputs of these two runs are in `runs_gaussian_model/black_p/`. The series of black phosphorus was therefore repeated with Fermi-Dirac smearing at 300 K (`black_p_smear`), which is complete for *N* = 5, ..., 10 with both codes. Both series are in the table and in the figure.
- In total 20 series and 250 band-structure results: 125 with the current CP2K master and 125 with the pull request.

## Code versions

Every series was run with the current CP2K master and with the pull request on the same cluster (Otus, PC2 Paderborn), because the automatically generated RI basis (`AUTO_RI`) differs between clusters. Each run used one node with 12 MPI ranks and 16 threads per rank.

The benchmark was run with the first version of the pull request, in which *α* = 1/|***G***_min|² without the bound by the supercell of the k mesh. The final *α* differs from it for four runs only: hBN on 5×5×5 and MoS₂ on 5×5×5, 6×6×6 and 7×7×7. These four were rerun with the final code of the pull request; the table, the figure and `runs_gaussian_model/` contain the rerun values. The treatment of a mesh of one point, which was also added after the first version, does not act on meshes with more than one point.

## Settings

G₀W₀@PBE with Padé analytic continuation and 30 time and frequency points. Basis sets aug-DZVP-MOLOPT-GTH-q*n*-tier-2 (file `BASIS_AUG_MOLOPT_GTH`) with GTH-PBE pseudopotentials, RI basis from `AUTO_RI` with `RI_AO_RATIO 3`, real-space grid with `RS_AO_RATIO 20`, `CUTOFF 1200`, `REL_CUTOFF 80`, SCF with Broyden mixing. The settings are the same for all crystals; the input of each crystal is `runs_gaussian_model/<crystal>/gw_template.inp` with `KMESH` as placeholder for *N*. Reported are the valence band maximum (VBM), the conduction band minimum (CBM) and the gap at Γ in eV.

## Result

![](fig_gaussian_model_gap_vs_kmesh.png)

The figure shows the G₀W₀ gap at Γ against *N* for all 20 series. With the current CP2K master (open circles, dashed) the gap alternates between even and odd *N*; with the pull request (filled squares) it changes smoothly.

- Even/odd alternation of the VBM, measured as the largest |*E*(*N*+1) − 2*E*(*N*) + *E*(*N*−1)|/2 for *N* ≥ 6: 18–87 meV with the current CP2K master and 0.5–12 meV with the pull request, for 18 of the 19 crystals (all but black phosphorus).
- The same measure for the gap with the pull request: at most 2 meV for 14 crystals; hBN 15 meV (one step from 5×5×5 to 6×6×6, flat within 1 meV from 7×7×7), ZnO 7.5 meV (monotonic convergence), diamond 4 meV, Bi₂Se₃ 28 meV (a step of 50 meV in the CBM between 6×6×6 and 7×7×7 that both codes show).
- Both codes converge to the same values: the mean of *N* = 9 and 10 of the current CP2K master differs from the pull request at *N* = 10 by at most 2 meV in the gap and 6.5 meV in the VBM (18 crystals).
- Choice of the cell: the VBM of the skewed cells of Si, CsCl and AlN differs from the VBM of the standard cell by up to 33 meV with the current CP2K master and by at most 3 meV with the pull request.
- On two single meshes the gap of the pull request is further from its value at *N* = 10 than the gap of the current CP2K master: ZnO 6×6×6 (−24 against −12 meV) and Bi₂Se₃ 7×7×7 (+7 against +2 meV). There the alternating error of the current CP2K master cancels by chance.
- Black phosphorus is the one crystal without an improvement of the gap. With smearing at 300 K the gap for *N* = 5, ..., 10 is 2.647, 2.716, 2.626, 2.674, 2.635, 2.633 eV with the pull request and 2.635, 2.705, 2.621, 2.678, 2.695, 2.646 eV with the current CP2K master. The scatter of about 80 meV is in the CBM of both codes: the PBE gap itself changes with the mesh (0.223 eV, 0.129 eV, metallic, 0.152 eV, metallic, metallic for *N* = 5, ..., 10). The alternation of the VBM drops from 54 to 22 meV, and the gap changes from 9×9×9 to 10×10×10 by 2 meV with the pull request against 49 meV with the current CP2K master. The pull request neither causes nor cures this scatter.

## Proof runs

Three small tests of the two cases that the 19 crystals do not cover: a long cell with few mesh points along the long axis, and a mesh of one point. System: the H₂ crystal of regtest `QS/regtest-gw-realspace-kp/09` (basis from `REGTEST_BASIS`), run on Noctua 2 (PC2 Paderborn). "First version" is the pull request before the supercell bound of *α* and before the treatment of the mesh of one point.

### Long cell

H₂ in a 3×3×24 Å cell on Γ-centred *N*×*N*×*N* meshes (`proof_runs/long_cell/`). On such a mesh the supercell of the k mesh is short along the two short axes, and with *α* = 1/|***G***_min|² the periodic images of the model in that supercell are not negligible. With the bound *α* ≤ *L*_min²/144 the images have a weight below erfc(6) = 2·10⁻¹⁷.

![](proof_runs/long_cell/fig_long_cell_hf_vbm_vs_kmesh.png)

Hartree-Fock VBM in eV:

| *N* | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| current CP2K master | −4.192 | −8.596 | −9.522 | −10.009 | −10.155 | −10.279 |
| pull request, first version | −4.780 | −8.351 | −9.551 | −10.071 | −10.298 | −10.413 |
| pull request | −9.883 | −10.287 | −10.387 | −10.462 | −10.493 | −10.514 |

With the pull request the 3×3×3 mesh is 0.63 eV from the 8×8×8 value; with the current CP2K master it is 6.1 eV from its own 8×8×8 value. The log files in `proof_runs/long_cell/` also contain the Hartree-Fock CBM and the G₀W₀ band edges and gap.

### Mesh of one point (1×1×1)

16 H atoms (the H₂ crystal of regtest 09 doubled along each axis) in a 6 Å cubic supercell on a 1×1×1 mesh (`proof_runs/one_point/supercell_k1.inp`). On a mesh of one point the mesh point ***q*** = 0 has no neighbours to average over; the pull request then takes the ***G*** ≠ 0 terms of the model at ***q*** = 0 and, in 3D, the regular part of the ***G*** = 0 term, 4π exp(−*αq*²)/*q*² = 4π/*q*² − 4π*α* + O(*q*²), as in the Ewald sum. Energies in eV:

| Code | HF VBM | HF CBM | G₀W₀ VBM | G₀W₀ CBM | G₀W₀ gap |
|---|---|---|---|---|---|
| current CP2K master | −8.976 | 23.745 | −9.475 | 23.939 | 33.414 |
| pull request, first version | −11.617 | 23.745 | −12.236 | 24.111 | 36.347 |
| pull request | −9.921 | 23.745 | −10.364 | 23.906 | 34.270 |
| pull request with *α*/2 | −9.921 | 23.745 | −10.364 | 23.906 | 34.270 |

The result of the pull request does not depend on *α* (`proof_runs/one_point/ALPHA_HALF.txt` describes the one changed line of the run with *α*/2). For a unit charge in a cubic cell of edge *L*, the coefficient of the correction of the bare Coulomb interaction is 2.443/*L* with the current CP2K master, 3.545/*L* with the first version, and with the pull request it equals the exact Madelung value 2.837/*L*. The folder also contains the 3 Å unit cell on a 2×2×2 mesh (`unit_cell_k2.inp`) with all four codes.

### Regtest 24

The new regtest `24_RIRS_G0W0_PBE_periodic_H2_k1.inp` (H₂ in the 3 Å cubic cell of regtest 09 on a 1×1×1 mesh, `proof_runs/regtest_24/`) gives a G₀W₀ VBM of −10.952 eV, a CBM of 25.036 eV and a gap of 35.988 eV, identical with *α*/2. The Hartree-Fock VBM is −10.720 eV; without the regular part of the ***G*** = 0 term (`pull_request_second_version`) it is −10.302 eV. The shift of 0.418 eV equals 4π*α*/*Ω* with *α* = 0.0625 Å² and the cell volume *Ω* = 27 Å³. The run time is 5.5 s (regtest 09: 5.8 s) with 2 MPI ranks and 2 threads per rank.

## Table of all test cases

G₀W₀@PBE band edges at Γ in eV, from `results_gaussian_model.txt`; "–" means that no result exists (black phosphorus on 9×9×9: the SCF does not converge, see the test set). The table is written by `scripts/table_of_all_test_cases.py`.

| Crystal | k mesh | VBM (current CP2K master) | CBM (current CP2K master) | gap (current CP2K master) | VBM (pull request) | CBM (pull request) | gap (pull request) |
|---|---|---|---|---|---|---|---|
| Si | 5×5×5 | 4.944 | 8.129 | 3.185 | 4.909 | 8.096 | 3.187 |
| Si | 6×6×6 | 4.882 | 8.070 | 3.188 | 4.903 | 8.091 | 3.188 |
| Si | 7×7×7 | 4.919 | 8.106 | 3.187 | 4.900 | 8.089 | 3.189 |
| Si | 8×8×8 | 4.887 | 8.076 | 3.189 | 4.899 | 8.088 | 3.189 |
| Si | 9×9×9 | 4.910 | 8.098 | 3.188 | 4.899 | 8.088 | 3.189 |
| Si | 10×10×10 | 4.891 | 8.080 | 3.189 | 4.898 | 8.087 | 3.189 |
| Si, skewed cell | 5×5×5 | 4.911 | 8.108 | 3.197 | 4.912 | 8.098 | 3.186 |
| Si, skewed cell | 6×6×6 | 4.883 | 8.073 | 3.190 | 4.905 | 8.092 | 3.187 |
| Si, skewed cell | 7×7×7 | 4.914 | 8.102 | 3.188 | 4.902 | 8.089 | 3.187 |
| Si, skewed cell | 8×8×8 | 4.893 | 8.080 | 3.187 | 4.900 | 8.088 | 3.188 |
| Si, skewed cell | 9×9×9 | 4.907 | 8.094 | 3.187 | 4.899 | 8.088 | 3.189 |
| Si, skewed cell | 10×10×10 | 4.894 | 8.082 | 3.188 | 4.899 | 8.087 | 3.188 |
| NaCl | 5×5×5 | -1.606 | 6.237 | 7.843 | -1.645 | 6.212 | 7.857 |
| NaCl | 6×6×6 | -1.670 | 6.193 | 7.863 | -1.647 | 6.210 | 7.857 |
| NaCl | 7×7×7 | -1.627 | 6.223 | 7.850 | -1.647 | 6.210 | 7.857 |
| NaCl | 8×8×8 | -1.661 | 6.200 | 7.861 | -1.648 | 6.209 | 7.857 |
| NaCl | 9×9×9 | -1.636 | 6.217 | 7.853 | -1.648 | 6.209 | 7.857 |
| NaCl | 10×10×10 | -1.657 | 6.203 | 7.860 | -1.648 | 6.209 | 7.857 |
| CsBr | 5×5×5 | 0.504 | 7.133 | 6.629 | 0.472 | 7.110 | 6.638 |
| CsBr | 6×6×6 | 0.425 | 7.076 | 6.651 | 0.471 | 7.110 | 6.639 |
| CsBr | 7×7×7 | 0.487 | 7.122 | 6.635 | 0.471 | 7.110 | 6.639 |
| CsBr | 8×8×8 | 0.444 | 7.092 | 6.648 | 0.470 | 7.110 | 6.640 |
| CsBr | 9×9×9 | 0.480 | 7.118 | 6.638 | 0.470 | 7.111 | 6.641 |
| CsBr | 10×10×10 | 0.453 | 7.099 | 6.646 | 0.470 | 7.111 | 6.641 |
| CsCl | 5×5×5 | 0.224 | 7.972 | 7.748 | 0.190 | 7.948 | 7.758 |
| CsCl | 6×6×6 | 0.140 | 7.915 | 7.775 | 0.189 | 7.949 | 7.760 |
| CsCl | 7×7×7 | 0.206 | 7.962 | 7.756 | 0.188 | 7.949 | 7.761 |
| CsCl | 8×8×8 | 0.161 | 7.930 | 7.769 | 0.188 | 7.950 | 7.762 |
| CsCl | 9×9×9 | 0.199 | 7.957 | 7.758 | 0.188 | 7.950 | 7.762 |
| CsCl | 10×10×10 | 0.170 | 7.938 | 7.768 | 0.188 | 7.950 | 7.762 |
| CsCl | 11×11×11 | 0.195 | 7.955 | 7.760 | 0.188 | 7.950 | 7.762 |
| CsCl | 12×12×12 | 0.175 | 7.941 | 7.766 | 0.187 | 7.950 | 7.763 |
| CsCl | 13×13×13 | 0.193 | 7.954 | 7.761 | 0.187 | 7.950 | 7.763 |
| CsCl | 14×14×14 | 0.178 | 7.944 | 7.766 | 0.187 | 7.950 | 7.763 |
| CsCl | 15×15×15 | 0.191 | 7.953 | 7.762 | 0.187 | 7.950 | 7.763 |
| CsCl | 16×16×16 | 0.180 | 7.945 | 7.765 | 0.187 | 7.950 | 7.763 |
| CsCl, skewed cell | 5×5×5 | 0.221 | 7.968 | 7.747 | 0.193 | 7.949 | 7.756 |
| CsCl, skewed cell | 6×6×6 | 0.168 | 7.931 | 7.763 | 0.190 | 7.949 | 7.759 |
| CsCl, skewed cell | 7×7×7 | 0.204 | 7.960 | 7.756 | 0.189 | 7.949 | 7.760 |
| CsCl, skewed cell | 8×8×8 | 0.176 | 7.940 | 7.764 | 0.188 | 7.950 | 7.762 |
| CsCl, skewed cell | 9×9×9 | 0.197 | 7.956 | 7.759 | 0.188 | 7.950 | 7.762 |
| CsCl, skewed cell | 10×10×10 | 0.179 | 7.944 | 7.765 | 0.188 | 7.950 | 7.762 |
| MgO | 5×5×5 | 5.350 | 12.788 | 7.438 | 5.297 | 12.752 | 7.455 |
| MgO | 6×6×6 | 5.263 | 12.721 | 7.458 | 5.293 | 12.749 | 7.456 |
| MgO | 7×7×7 | 5.320 | 12.766 | 7.446 | 5.292 | 12.747 | 7.455 |
| MgO | 8×8×8 | 5.275 | 12.731 | 7.456 | 5.292 | 12.747 | 7.455 |
| MgO | 9×9×9 | 5.309 | 12.758 | 7.449 | 5.292 | 12.746 | 7.454 |
| MgO | 10×10×10 | 5.281 | 12.737 | 7.456 | 5.292 | 12.746 | 7.454 |
| LiF | 5×5×5 | -3.085 | 10.516 | 13.601 | -3.149 | 10.485 | 13.634 |
| LiF | 6×6×6 | -3.188 | 10.464 | 13.652 | -3.150 | 10.486 | 13.636 |
| LiF | 7×7×7 | -3.117 | 10.504 | 13.621 | -3.150 | 10.487 | 13.637 |
| LiF | 8×8×8 | -3.172 | 10.474 | 13.646 | -3.150 | 10.486 | 13.636 |
| LiF | 9×9×9 | -3.130 | 10.497 | 13.627 | -3.150 | 10.487 | 13.637 |
| LiF | 10×10×10 | -3.165 | 10.479 | 13.644 | -3.150 | 10.487 | 13.637 |
| AlN | 5×5×5 | 4.984 | 10.762 | 5.778 | 4.948 | 10.734 | 5.786 |
| AlN | 6×6×6 | 4.885 | 10.683 | 5.798 | 4.943 | 10.730 | 5.787 |
| AlN | 7×7×7 | 4.959 | 10.742 | 5.783 | 4.941 | 10.728 | 5.787 |
| AlN | 8×8×8 | 4.907 | 10.700 | 5.793 | 4.941 | 10.727 | 5.786 |
| AlN | 9×9×9 | 4.951 | 10.735 | 5.784 | 4.940 | 10.727 | 5.787 |
| AlN | 10×10×10 | 4.919 | 10.709 | 5.790 | 4.940 | 10.726 | 5.786 |
| AlN, skewed cell | 5×5×5 | 4.982 | 10.758 | 5.776 | 4.948 | 10.733 | 5.785 |
| AlN, skewed cell | 6×6×6 | 4.896 | 10.690 | 5.794 | 4.943 | 10.730 | 5.787 |
| AlN, skewed cell | 7×7×7 | 4.958 | 10.741 | 5.783 | 4.941 | 10.728 | 5.787 |
| AlN, skewed cell | 8×8×8 | 4.914 | 10.705 | 5.791 | 4.940 | 10.727 | 5.787 |
| AlN, skewed cell | 9×9×9 | 4.950 | 10.734 | 5.784 | 4.940 | 10.726 | 5.786 |
| AlN, skewed cell | 10×10×10 | 4.923 | 10.712 | 5.789 | 4.940 | 10.726 | 5.786 |
| GaN | 5×5×5 | 5.607 | 8.112 | 2.505 | 5.573 | 8.084 | 2.511 |
| GaN | 6×6×6 | 5.509 | 8.033 | 2.524 | 5.564 | 8.079 | 2.515 |
| GaN | 7×7×7 | 5.579 | 8.090 | 2.511 | 5.561 | 8.076 | 2.515 |
| GaN | 8×8×8 | 5.529 | 8.048 | 2.519 | 5.560 | 8.074 | 2.514 |
| GaN | 9×9×9 | 5.571 | 8.081 | 2.510 | 5.560 | 8.073 | 2.513 |
| GaN | 10×10×10 | 5.540 | 8.055 | 2.515 | 5.560 | 8.072 | 2.512 |
| hBN | 5×5×5 | 0.790 | 8.956 | 8.166 | 0.743 | 8.932 | 8.189 |
| hBN | 6×6×6 | 0.680 | 8.896 | 8.216 | 0.721 | 8.933 | 8.212 |
| hBN | 7×7×7 | 0.741 | 8.938 | 8.197 | 0.721 | 8.927 | 8.206 |
| hBN | 8×8×8 | 0.695 | 8.904 | 8.209 | 0.720 | 8.925 | 8.205 |
| hBN | 9×9×9 | 0.730 | 8.931 | 8.201 | 0.719 | 8.924 | 8.205 |
| hBN | 10×10×10 | 0.702 | 8.910 | 8.208 | 0.719 | 8.923 | 8.204 |
| SrTiO₃ | 5×5×5 | 6.947 | 10.887 | 3.940 | 6.917 | 10.862 | 3.945 |
| SrTiO₃ | 6×6×6 | 6.873 | 10.830 | 3.957 | 6.916 | 10.867 | 3.951 |
| SrTiO₃ | 7×7×7 | 6.931 | 10.881 | 3.950 | 6.915 | 10.868 | 3.953 |
| SrTiO₃ | 8×8×8 | 6.891 | 10.848 | 3.957 | 6.915 | 10.868 | 3.953 |
| SrTiO₃ | 9×9×9 | 6.925 | 10.876 | 3.951 | 6.915 | 10.868 | 3.953 |
| SrTiO₃ | 10×10×10 | 6.900 | 10.855 | 3.955 | 6.916 | 10.868 | 3.952 |
| TiO₂ (rutile) | 5×5×5 | 6.789 | 10.131 | 3.342 | 6.762 | 10.107 | 3.345 |
| TiO₂ (rutile) | 6×6×6 | 6.723 | 10.074 | 3.351 | 6.760 | 10.106 | 3.346 |
| TiO₂ (rutile) | 7×7×7 | 6.774 | 10.118 | 3.344 | 6.760 | 10.106 | 3.346 |
| TiO₂ (rutile) | 8×8×8 | 6.738 | 10.088 | 3.350 | 6.759 | 10.106 | 3.347 |
| TiO₂ (rutile) | 9×9×9 | 6.768 | 10.113 | 3.345 | 6.759 | 10.106 | 3.347 |
| TiO₂ (rutile) | 10×10×10 | 6.746 | 10.094 | 3.348 | 6.759 | 10.106 | 3.347 |
| MoS₂ (2H) | 5×5×5 | 8.866 | 11.435 | 2.569 | 8.803 | 11.386 | 2.583 |
| MoS₂ (2H) | 6×6×6 | 8.796 | 11.370 | 2.574 | 8.802 | 11.382 | 2.580 |
| MoS₂ (2H) | 7×7×7 | 8.815 | 11.392 | 2.577 | 8.799 | 11.380 | 2.581 |
| MoS₂ (2H) | 8×8×8 | 8.787 | 11.366 | 2.579 | 8.797 | 11.377 | 2.580 |
| MoS₂ (2H) | 9×9×9 | 8.802 | 11.381 | 2.579 | 8.795 | 11.375 | 2.580 |
| MoS₂ (2H) | 10×10×10 | 8.787 | 11.367 | 2.580 | 8.793 | 11.374 | 2.581 |
| ZnO (wurtzite) | 5×5×5 | 3.975 | 4.657 | 0.682 | 3.941 | 4.632 | 0.691 |
| ZnO (wurtzite) | 6×6×6 | 3.870 | 4.602 | 0.732 | 3.925 | 4.645 | 0.720 |
| ZnO (wurtzite) | 7×7×7 | 3.936 | 4.665 | 0.729 | 3.918 | 4.652 | 0.734 |
| ZnO (wurtzite) | 8×8×8 | 3.883 | 4.630 | 0.747 | 3.915 | 4.655 | 0.740 |
| ZnO (wurtzite) | 9×9×9 | 3.925 | 4.664 | 0.739 | 3.913 | 4.657 | 0.744 |
| ZnO (wurtzite) | 10×10×10 | 3.892 | 4.641 | 0.749 | 3.913 | 4.657 | 0.744 |
| Bi₂Se₃ | 5×5×5 | 4.351 | 4.756 | 0.405 | 4.315 | 4.734 | 0.419 |
| Bi₂Se₃ | 6×6×6 | 4.322 | 4.742 | 0.420 | 4.313 | 4.733 | 0.420 |
| Bi₂Se₃ | 7×7×7 | 4.329 | 4.794 | 0.465 | 4.312 | 4.782 | 0.470 |
| Bi₂Se₃ | 8×8×8 | 4.315 | 4.774 | 0.459 | 4.310 | 4.774 | 0.464 |
| Bi₂Se₃ | 9×9×9 | 4.319 | 4.779 | 0.460 | 4.309 | 4.771 | 0.462 |
| Bi₂Se₃ | 10×10×10 | 4.310 | 4.772 | 0.462 | 4.308 | 4.771 | 0.463 |
| black phosphorus | 5×5×5 | 4.777 | 7.458 | 2.681 | 4.749 | 7.433 | 2.684 |
| black phosphorus | 6×6×6 | 4.741 | 7.427 | 2.686 | 4.759 | 7.442 | 2.683 |
| black phosphorus | 7×7×7 | 4.795 | 7.413 | 2.618 | 4.786 | 7.402 | 2.616 |
| black phosphorus | 8×8×8 | 4.741 | 7.431 | 2.690 | 4.753 | 7.442 | 2.689 |
| black phosphorus | 9×9×9 | – | – | – | – | – | – |
| black phosphorus | 10×10×10 | 4.735 | 7.431 | 2.696 | 4.743 | 7.437 | 2.694 |
| black phosphorus, 300 K | 5×5×5 | 4.775 | 7.410 | 2.635 | 4.745 | 7.392 | 2.647 |
| black phosphorus, 300 K | 6×6×6 | 4.726 | 7.431 | 2.705 | 4.746 | 7.462 | 2.716 |
| black phosphorus, 300 K | 7×7×7 | 4.785 | 7.406 | 2.621 | 4.767 | 7.393 | 2.626 |
| black phosphorus, 300 K | 8×8×8 | 4.736 | 7.414 | 2.678 | 4.744 | 7.418 | 2.674 |
| black phosphorus, 300 K | 9×9×9 | 4.772 | 7.467 | 2.695 | 4.751 | 7.386 | 2.635 |
| black phosphorus, 300 K | 10×10×10 | 4.745 | 7.391 | 2.646 | 4.751 | 7.384 | 2.633 |
| diamond | 5×5×5 | 10.561 | 17.989 | 7.428 | 10.504 | 17.937 | 7.433 |
| diamond | 6×6×6 | 10.460 | 17.901 | 7.441 | 10.494 | 17.938 | 7.444 |
| diamond | 7×7×7 | 10.521 | 17.965 | 7.444 | 10.491 | 17.938 | 7.447 |
| diamond | 8×8×8 | 10.470 | 17.918 | 7.448 | 10.490 | 17.938 | 7.448 |
| diamond | 9×9×9 | 10.509 | 17.954 | 7.445 | 10.490 | 17.938 | 7.448 |
| diamond | 10×10×10 | 10.477 | 17.925 | 7.448 | 10.491 | 17.938 | 7.447 |

## Folders and files

- `runs_gaussian_model/<crystal>/`: input template `gw_template.inp` and, for each code (`current_cp2k_master/`, `pull_request/`) and each mesh (`k<N>/`), the input `gw.inp`, the output `gw.out` and the band structure file `bandstructure_SCF_and_G0W0`.
- `results_gaussian_model.txt`: crystal, code, *N*, VBM, CBM and gap at Γ in eV for all 250 results.
- `fig_gaussian_model_gap_vs_kmesh.png` (and `.pdf`): the figure above.
- `proof_runs/long_cell/`, `proof_runs/one_point/`, `proof_runs/regtest_24/`: inputs, outputs and log files of the proof runs; `proof_runs/run_series.sh` and `proof_runs/one_point/run_one_point.sh` are the scripts that ran them.
- `scripts/`: `gamma_gaps.sh` reads the band edges at Γ from the band structure files, `plot_gaussian_model.py` and `plot_long_cell.py` draw the two figures, `table_of_all_test_cases.py` writes the table above, `make_inputs.py` writes the input templates of the nine crystals of the earlier test and `run_otus_one.sbatch` is the job script.
- `earlier_wigner_seitz_version/`: the earlier version of the pull request, which integrated the model over the Wigner-Seitz cell of the reciprocal lattice, with its benchmark and its own README. The periodic Gaussian model replaces it.
