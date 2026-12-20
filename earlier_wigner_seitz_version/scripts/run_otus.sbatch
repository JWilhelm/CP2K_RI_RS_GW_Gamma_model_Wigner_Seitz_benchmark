#!/bin/bash
# G0W0 with runtime_wsfix = PR #7027 head + sigma_x_kmesh_and_sigma_c_head_fix.patch (PR session's aegwfix) + sigma_x_and_w_gamma_model_wigner_seitz.patch (Γ model of Σx and W on the Wigner-Seitz cell). No DIAG code.
#SBATCH --exclusive --no-requeue
L=<run_folder>/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_otus_forces/libint_install
M=<run_folder>/39_gw_p44/0074_ae_vbm_tail
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
export CP2K_DATA_DIR=$M/source/data
LD_LIBRARY_PATH=$M/runtime_wsfix:$L/lib:/opt/software/pc2/EB-SW/software/GCCcore/14.3.0/lib64:$LD_LIBRARY_PATH srun -n $SLURM_NTASKS -c $SLURM_CPUS_PER_TASK --cpu-bind=cores $M/runtime_wsfix/cp2k.psmp -i gw.inp -o gw.out > gw.log 2>&1 < /dev/null
