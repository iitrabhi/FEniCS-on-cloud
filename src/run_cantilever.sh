#!/bin/bash
#SBATCH --job-name=cantilever
#SBATCH --output=cantilever_%j.out
#SBATCH --ntasks=4
#SBATCH --partition=debug

source /etc/profile.d/conda.sh
conda activate fenics

mpirun -n 4 python cantilever.py
