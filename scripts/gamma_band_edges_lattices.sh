#!/bin/bash
# Band edges at Γ (k point 1 of the band-structure output) of G₀W₀@PBE for every finished run:
# prints "system code N VBM CBM gap" (eV); code master = current CP2K master, pr = this pull request.
cd <run_folder>
for s in si si_skewed mgo lif cscl aln aln_skewed gan hbn; do for c in master pr; do for N in 5 6 7 8 9 10; do
  d=$s/$c/k$N; f=$d/bandstructure_SCF_and_G0W0
  [ -f $f ] && grep -q "PROGRAM ENDED" $d/gw.out || continue
  awk -v s=$s -v c=$c -v N=$N '/kpoint:/{k=$2} k==1 && /\(occ\)/{if(v==""||$NF>v)v=$NF}
    k==1 && /\(vir\)/{if(b==""||$NF<b)b=$NF} END{printf "%-10s %-6s %2d %.3f %.3f %.3f\n",s,c,N,v,b,b-v}' $f
done; done; done
