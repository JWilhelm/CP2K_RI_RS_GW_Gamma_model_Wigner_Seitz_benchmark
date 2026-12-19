#!/bin/bash
# G0W0 at the k meshes 5x5x5 ... 10x10x10 one after the other (whole node each), for one system and one code.
# Usage: sbatch --export=ALL,SYS=<system>,CODE=<master|pr> run_noctua.sbatch
#SBATCH --exclusive --no-requeue -N 1 --ntasks-per-node=8 --cpus-per-task=16 -p normal -t 10:00:00
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
R=<cp2k_folder>
case $CODE in master) RT=$R/runtime_master ;; pr) RT=$R/runtime_wsfix ;; pr3) RT=$R/runtime_wsfix3 ;; esac
export CP2K_DATA_DIR=$R/source/data LD_LIBRARY_PATH=$RT:$LD_LIBRARY_PATH OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
cd $SLURM_SUBMIT_DIR/$SYS
for N in 5 6 7 8 9 10; do
  D=${CODE}_noctua/k$N; mkdir -p $D; cd $D
  if ! grep -q 'PROGRAM ENDED' gw.out 2>/dev/null; then
    sed "s/KMESH/$N/g" ../../gw_template.inp > gw.inp
    echo "k$N start $(date)"; srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $RT/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
    echo "k$N end $(date)"; rm -f *.wfn* *.kp *RESTART* 2>/dev/null
  fi
  cd ../..
done
