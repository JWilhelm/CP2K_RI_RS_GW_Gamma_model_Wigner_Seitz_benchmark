#!/bin/bash
# Γ valence band maximum (VBM) and conduction band minimum (CBM): ε_DFT, Σ_c, Σ_x, v_xc and G0W0 quasiparticle energy (eV)
# from bandstructure_SCF_and_G0W0 of each run folder given as argument.
for f in "$@"; do awk -v f="$f" '/kpoint:/{n++} n==1 && /\(occ\)/{v=$0} n==1 && /\(vir\)/ && !c{c=$0} END{split(v,a);split(c,b);printf "%-40s VBM eps %8s Sc %7s Sx %8s vxc %8s GW %7s | CBM Sc %7s Sx %8s GW %7s\n",f,a[4],a[5],a[6],a[7],a[8],b[5],b[6],b[8]}' $f/bandstructure_SCF_and_G0W0; done
