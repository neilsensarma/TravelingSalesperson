"""
exec.py
Main executable for the TSP project.
Handles:
    -inst <filename>
    -alg  <BF | Approx | LS>
    -time <cutoff_in_seconds>  
    [-seed <random_seed>] 
"""

import argparse
import os
import time

from brute_force import brute_force_solver
from approx import approx_solver
from local_search import local_search_solver

# -----------------------------------------------------
# ---------------------- Helpers ----------------------
# -----------------------------------------------------

def read_tsp_file(filename):
    coords = []
    start_reading = False

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()

            if "DIMENSION" in line: 
                number_of_cities = int(line.split()[-1]) 
                coords = [None] * number_of_cities 
                continue

            if line == "NODE_COORD_SECTION":
                start_reading = True
                continue

            if line == "EOF":
                break

            if start_reading:
                parts = line.split()
                idx = int(parts[0])
                x = float(parts[1])
                y = float(parts[2])
                coords[idx - 1] = (x, y)

    return coords

def write_solution(instance, alg, cutoff, seed, cost, tour, runtime):

    os.makedirs("Output", exist_ok=True)

    outname = f"Output/{instance}_{alg}_{cutoff}_{seed}.sol"

    route_1_based = [str(v + 1) for v in tour] # convert to 1-based indexing

    with open(outname, "w") as f:
        f.write(f"{cost}\n")
        f.write(",".join(route_1_based))
        f.write(f"\n{runtime:.6f}")

    print(f"Solution saved to {outname}")

def compute_distance_matrix(coords):
    n = len(coords)
    dist = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            d = int(round(((coords[i][0] - coords[j][0])**2 + (coords[i][1] - coords[j][1])**2)**0.5))
            dist[i][j] = d
            dist[j][i] = d
    return dist

# -----------------------------------------------------
# ---------------------- Main -------------------------
# -----------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-inst", required=True, help="Input TSP filename", metavar="<filename>")
    parser.add_argument("-alg", required=True,  choices=["BF", "Approx", "LS"], help="Algorithm: BF | Approx | LS")
    parser.add_argument("-time", required=True, type=int, metavar="<cutoff_in_seconds>")
    parser.add_argument("-seed", type=int, metavar="<random_seed>")

    args = parser.parse_args()

    instance, alg, cutoff, seed = os.path.basename(args.inst).split(".")[0], args.alg, args.time, args.seed

    coords = read_tsp_file(args.inst)
    dist_matrix = compute_distance_matrix(coords)

    start_time = time.time()

    if alg == "BF":
        tour = brute_force_solver(dist_matrix, cutoff, start_time)

    elif alg == "Approx":
        tour = approx_solver(dist_matrix)

    elif alg == "LS":
        tour = local_search_solver(dist_matrix, cutoff, seed)

    runtime = time.time() - start_time

    print(f"Runtime: {runtime:.6f} seconds")

    cost = sum(dist_matrix[tour[i]][tour[i+1]] for i in range(len(tour)-1))
    
    write_solution(instance, alg, cutoff, seed, cost, tour, runtime)