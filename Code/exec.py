"""
exec.py
--------
Main executable driver for the TSP project.

This file handles:
    - Reading TSP instance files in TSPLIB format
    - Constructing the Euclidean distance matrix
    - Running one of the following algorithms:
        * BF     – Brute Force search with cutoff
        * Approx – 2-approximation via MST preorder walk
        * LS     – Local Search (randomized, requires seed)
    - Timing algorithms
    - Converting results into 1-based indexing
    - Writing .sol output files in the required format

Usage example:
    python exec.py -inst DATA/Atlanta.tsp -alg Approx -time 600
    python exec.py -inst DATA/Atlanta.tsp -alg LS -time 300 -seed 7

Output:
    A .sol file placed in the /Output directory following:
        <instance>_<alg>_<cutoff>_<seed>.sol
    Approx does not use seed, but placeholder "_None" is stored.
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
    """
    Parse a TSP file and extract coordinates.

    Parameters
    ----------
    filename : str
        Path to the TSP instance.

    Returns
    -------
    coords : list of tuples
        A list of (x, y) coordinates for each city, 0-based indexing.
    """
    coords = []
    start_reading = False

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()

            # DIMENSION tells how many cities exist
            if "DIMENSION" in line: 
                number_of_cities = int(line.split()[-1]) 
                coords = [None] * number_of_cities 
                continue
            
            # Coordinates section begins
            if line == "NODE_COORD_SECTION":
                start_reading = True
                continue
            
            # Coordinates section ends
            if line == "EOF":
                break
            
            # Read coordinate entries
            if start_reading:
                parts = line.split()
                idx = int(parts[0])
                x = float(parts[1])
                y = float(parts[2])
                coords[idx - 1] = (x, y)

    return coords

def compute_distance_matrix(coords):
    """
    Construct a full Euclidean distance matrix.

    Parameters
    ----------
    coords : list of tuples
        Coordinates of all cities.

    Returns
    -------
    dist : list of lists
        NxN matrix of rounded Euclidean distances.
    """
    n = len(coords)
    dist = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            d = int(round(((coords[i][0] - coords[j][0])**2 + (coords[i][1] - coords[j][1])**2)**0.5))
            dist[i][j] = d
            dist[j][i] = d
    return dist

def write_solution(instance, alg, cutoff, seed, cost, tour, runtime):
    """
    Create a .sol file in the Output/ directory.

    Parameters
    ----------
    instance : str
        Instance name (e.g., "Atlanta").
    alg : str
        Algorithm used: "BF", "Approx", "LS".
    cutoff : int
        Given cutoff in seconds.
    seed : int or None
        Random seed (LS only).
    cost : float
        Total edge cost of the returned tour.
    tour : list
        The tour in 0-based indexing, ending where it started.
    runtime : float
        Total clock time of the algorithm.
    """
    # Create Output folder if missing
    os.makedirs("Output", exist_ok=True)

    # Correct filename patterns per algorithm
    outname = f"Output/{instance}_{alg}_{cutoff}_{seed}.sol"

    # Convert route to 1-based indexing as required
    route_1_based = [str(v + 1) for v in tour]

    # Write solution file
    with open(outname, "w") as f:
        f.write(f"{cost}\n")
        f.write(",".join(route_1_based))
        f.write(f"\n{runtime:.6f}")

    print(f"Solution saved to {outname}")

# -----------------------------------------------------
# ---------------------- Main -------------------------
# -----------------------------------------------------

if __name__ == "__main__":
    """
    Parse arguments, execute the chosen algorithm, compute runtime,
    and write solution files.
    """

    parser = argparse.ArgumentParser()
    parser.add_argument("-inst", required=True, help="Input TSP filename", metavar="<filename>")
    parser.add_argument("-alg", required=True,  choices=["BF", "Approx", "LS"], help="Algorithm: BF | Approx | LS")
    parser.add_argument("-time", required=True, type=int, metavar="<cutoff_in_seconds>")
    parser.add_argument("-seed", type=int, metavar="<random_seed>")

    args = parser.parse_args()

    # Extracted info
    instance, alg, cutoff, seed = os.path.basename(args.inst).split(".")[0], args.alg, args.time, args.seed

    # Read and build problem data
    coords = read_tsp_file(args.inst)
    dist_matrix = compute_distance_matrix(coords)

    # Time the chosen algorithm
    start_time = time.time()

    if alg == "BF":
        tour = brute_force_solver(dist_matrix, cutoff, start_time)

    elif alg == "Approx":
        tour = approx_solver(dist_matrix)

    elif alg == "LS":
        tour = local_search_solver(dist_matrix, cutoff, seed)

    runtime = time.time() - start_time

    print(f"Runtime: {runtime:.6f} seconds")

    # Compute final cost (tour ends with start city)
    cost = sum(dist_matrix[tour[i]][tour[i+1]] for i in range(len(tour)-1))
    
    # Save .sol file
    write_solution(instance, alg, cutoff, seed, cost, tour, runtime)