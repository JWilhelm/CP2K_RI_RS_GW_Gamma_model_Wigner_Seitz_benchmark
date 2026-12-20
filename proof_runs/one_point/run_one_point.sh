R=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0084_ws_gamma_model_pr
C=$1; RT=$2
export CP2K_DATA_DIR=$R/source/data LD_LIBRARY_PATH=$R/$RT:$LD_LIBRARY_PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
cd $R/source/tests/QS/regtest-gw-realspace-kp
for I in unit_cell_k2 supercell_k1; do
  D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0085_gaussian_gamma_model/one_point/$C/$I; mkdir -p $D; cp /scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0085_gaussian_gamma_model/one_point/$I.inp $D/run.inp
  nice -n 10 mpirun --bind-to none -n 2 $R/$RT/cp2k.psmp -i $D/run.inp -o $D/run.out > $D/run.log 2>&1 < /dev/null
  printf "%-7s %-13s" $C $I
  for s in "Hartree-Fock with SCF orbitals valence" "Hartree-Fock with SCF orbitals conduction" "G0W0 valence" "G0W0 conduction" "G0W0 indirect"; do grep "$s" $D/run.out | awk "{printf \"%9s\", \$NF}"; done; echo
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
done
