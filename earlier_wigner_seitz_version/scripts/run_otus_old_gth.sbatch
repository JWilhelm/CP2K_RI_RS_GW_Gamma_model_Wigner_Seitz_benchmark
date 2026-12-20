#!/bin/bash
# ZnO/ZnSe G0W0 with runtime_diag2 (PR #7027 head + k-mesh fix of Σx + Σc q→0 head fix + DIAG prints). Nodes, ranks, threads, partition, account from sbatch.
#SBATCH --exclusive --no-requeue
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
L=<run_folder>/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_otus_forces/libint_install
M=<run_folder>/39_gw_p44/0074_ae_vbm_tail
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
export CP2K_DATA_DIR=$M/source/data CP2K_DIAG_COMP_EXP=4
LD_LIBRARY_PATH=$M/runtime_diag2:$L/lib:$LD_LIBRARY_PATH srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $M/runtime_diag2/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
