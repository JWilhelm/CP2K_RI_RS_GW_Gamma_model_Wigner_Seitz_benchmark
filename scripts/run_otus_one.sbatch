#!/bin/bash
# G0W0 at one k mesh N=$MESH (whole node).
# Usage: sbatch --export=ALL,SYS=<system>,CODE=<master|pr> run_otus.sbatch
#SBATCH --exclusive --no-requeue -N 1 --ntasks-per-node=12 --cpus-per-task=16 -p normal -t 05:00:00
L=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_otus_forces/libint_install
R=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0084_ws_lattices
case $CODE in master) RT=$R/runtime_master ;; pr) RT=$R/runtime_pr ;; pr_shell) RT=$R/runtime_pr_shell ;; gauss1) RT=$R/runtime_gauss1 ;; gauss2) RT=$R/runtime_gauss2 ;; esac
export CP2K_DATA_DIR=$R/source_master/data LD_LIBRARY_PATH=$RT:$L/lib:/opt/software/pc2/EB-SW/software/GCCcore/14.3.0/lib64:$LD_LIBRARY_PATH OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
cd $SLURM_SUBMIT_DIR/$SYS
for N in $MESH; do
  D=${CODE}_otus/k$N; mkdir -p $D; cd $D
  if ! grep -q 'PROGRAM ENDED' gw.out 2>/dev/null; then
    sed "s/KMESH/$N/g" ../../gw_template.inp > gw.inp
    echo "k$N start $(date)"; srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $RT/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
    echo "k$N end $(date)"; rm -f *.wfn* *.kp *RESTART* 2>/dev/null
  fi
  cd ../..
done
