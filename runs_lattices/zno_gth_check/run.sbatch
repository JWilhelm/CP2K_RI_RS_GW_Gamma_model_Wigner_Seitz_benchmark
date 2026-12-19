#!/bin/bash
# ZnO GTH G0W0 (input of 0080 zno_gth_kN) with runtime_$RT (master = current CP2K master, wsfix = master + Wigner-Seitz Γ model)
#SBATCH --exclusive --no-requeue
C=<cp2k_folder>
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
export CP2K_DATA_DIR=$C/source/data OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $C/runtime_${RT:?}/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
