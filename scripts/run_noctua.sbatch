#!/bin/bash
# G0W0 with Noctua runtime_wsfixspg: same sources as Otus runtime_wsfix (PR #7027 head 0964c93 + aegwfix + Wigner-Seitz patch; all 1746 src md5 equal), built with spglib as on Otus.
#SBATCH --exclusive --no-requeue
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
M=<run_folder>/39_gw_p44/0074_ae_vbm_tail
export CP2K_DATA_DIR=$M/source/data LD_LIBRARY_PATH=$M/runtime_wsfixspg:$LD_LIBRARY_PATH OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $M/runtime_wsfixspg/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
