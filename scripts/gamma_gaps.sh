#!/bin/bash
# G0W0 and DFT direct gap at Γ (k-point 1) for every system, code and mesh of the 0084 lattice benchmark (Otus)
cd /scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0084_ws_lattices
for s in si si_skewed nacl csbr cscl cscl_skewed mgo lif aln aln_skewed gan hbn srtio3 tio2_rutile mos2_2h zno_wurtzite bi2se3 black_p black_p_smear c; do
 for c in gauss1 gauss2 master; do
  for k in 5 6 7 8 9 10 11 12 13 14 15 16; do
   f=$s/${c}_otus/k$k/bandstructure_SCF_and_G0W0
   [ -f $f ] || continue
   awk -v s=$s -v c=$c -v k=$k '/kpoint:/{kp=$2} kp==1 && $2=="(occ)"{if(vb==""||$NF>vb)vb=$NF} kp==1 && $2=="(vir)"{if(cb==""||$NF<cb)cb=$NF} END{if(vb!=""&&cb!="")printf "%s %s %d %.4f %.4f %.4f\n",s,c,k,vb,cb,cb-vb}' $f
  done
 done
done
