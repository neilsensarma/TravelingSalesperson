"""
ls_automator.py

We use this helper script to run the local search (LS) algorithm on all TSP
instances for multiple random seeds.
"""

import os
import sys
import subprocess
import multiprocessing

def run_ls_task(task):
    """This function's role is to run one LS job for a single instance and a single seed."""
    tsp_file, cutoff, seed = task
    instance_name = os.path.basename(tsp_file)
    print(f"Running LS on {instance_name} with seed {seed} and cutoff {cutoff}s")

    cmd = [
        "python3",
        "exec.py",
        "-inst",
        tsp_file,
        "-alg",
        "LS",
        "-time",
        str(cutoff),
        "-seed",
        str(seed),
    ]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 ls_automator.py <data_dir> [cutoff] [num_seeds]")
        sys.exit(1)

    data_dir = sys.argv[1]
    # We set the cutoff to 60 seconds, and seeds from 1 to 10:
    cutoff = int(sys.argv[2]) if len(sys.argv) >= 3 else 60
    num_seeds = int(sys.argv[3]) if len(sys.argv) >= 4 else 10
    tsp_files = sorted(
        os.path.join(data_dir, fname)
        for fname in os.listdir(data_dir)
        if fname.endswith(".tsp")
    )

    if not tsp_files:
        print(f"No .tsp files found in {data_dir}")
        sys.exit(1)

    # Here, we build the list of tasks, one per (instance, seed)
    tasks = []
    for tsp_file in tsp_files:
        for seed in range(1, num_seeds + 1):
            tasks.append((tsp_file, cutoff, seed))

    # Running in parallel (more efficient):
    num_workers = min(4, multiprocessing.cpu_count())
    with multiprocessing.Pool(num_workers) as pool:
        pool.map(run_ls_task, tasks)

    print("All LS jobs finished.")