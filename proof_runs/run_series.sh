# usage: bash run_series.sh <series dir> <template> <code label> <runtime> <mesh sed pattern N> <meshes...>
R=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0084_ws_gamma_model_pr
B=$1; T=$2; C=$3; RT=$4; shift 4
export CP2K_DATA_DIR=$R/source/data LD_LIBRARY_PATH=$R/$RT:$LD_LIBRARY_PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
cd $R/source/tests/QS/regtest-gw-realspace-kp
for N in "$@"; do
  D=$B/$C/k$N; mkdir -p $D
  sed "s/KMESH/$N/g" $B/$T > $D/run.inp
  nice -n 10 mpirun --bind-to none -n 2 $R/$RT/cp2k.psmp -i $D/run.inp -o $D/run.out > $D/run.log 2>&1 < /dev/null
  printf "%-7s k%-3s" $C $N
  for s in "Hartree-Fock with SCF orbitals valence" "Hartree-Fock with SCF orbitals conduction" "G0W0 valence" "G0W0 conduction" "G0W0 indirect"; do grep "$s" $D/run.out | awk '{printf "%9s", $NF}'; done; echo
  rm -f *.wfn* *.kp *RESTART* 2>/dev/null
done
