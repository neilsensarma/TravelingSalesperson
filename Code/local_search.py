"""
local_search.py
Here, we implement a local search heuristic for the Traveling Salesman Problem.
We start from the MST-based Approx tour, then use 2 opt moves with a
simulated annealing acceptance rule to improve the tour under a time cutoff.
"""
import time
import random
import math
from approx import approx_solver

def compute_tour_cost(tour, dist_matrix):
    """
    Here, we compute the total cost of a tour (essentially cycle).
    """
    total_cost = 0
    n = len(tour)
    for i in range(n):
        u = tour[i]
        v = tour[(i + 1) % n]  # we wrap around to close the cycle
        total_cost += dist_matrix[u][v]

    return total_cost

def compute_two_opt_delta(tour, i, k, dist_matrix):
    """
    Here, we compute the change in tour cost if we reverse the segment
    tour[i:k+1]. We assume 1 <= i < k < len(tour).
    Also, we only look at the four endpoints around the segment since all
    other edges stay the same.
    """
    n = len(tour)
    a = tour[i - 1]
    b = tour[i]
    c = tour[k]
    d = tour[(k + 1) % n]
    cost_before = dist_matrix[a][b] + dist_matrix[c][d]
    cost_after = dist_matrix[a][c] + dist_matrix[b][d]

    return cost_after - cost_before

def apply_two_opt_move(tour, i, k):
    """
    Here, we build a new tour that is the same as the old one except that
    the segment tour[i:k+1] is reversed.
    """
    return tour[:i] + tour[i : k + 1][::-1] + tour[k + 1 :]


def local_search_solver(dist_matrix, cutoff, seed=None):
    """
    This is where we run a 2 opt local search with simulated annealing.

    Inputs are:
    dist_matrix : list of list of int
        Symmetric distance matrix for this TSP instance.
    cutoff : int or float
        Time limit in seconds that we must follow.
    seed : int or None
        Random seed so that we can reproduce the same run.

    Output:
    list of int
        Tour as a list of vertex indices where the starting city
        appears again at the end.
    """
    num_cities = len(dist_matrix)

    # For very small instances, we simply return the Approx tour directly.
    if num_cities <= 3:
        return approx_solver(dist_matrix)

    # Here, we seed the RNG so the same arguments give the same tour.
    if seed is None:
        seed = 0
    random.seed(seed)

    start_time = time.time()
    # First, we build the initial tour using the MST based Approx solver.
    approx_tour = approx_solver(dist_matrix)
    # Then, we drop the repeated start city so that we work with a simple cycle.
    current_tour = approx_tour[:-1]
    current_cost = compute_tour_cost(current_tour, dist_matrix)
    best_tour = list(current_tour)
    best_cost = current_cost

    # This is where we set the simulated annealing parameters.
    # We start with a temperature scaled to the average edge cost.
    temperature = current_cost / float(num_cities)
    min_temperature = 1e-3
    cooling_rate = 0.995
    # Here, we set how many 2 opt moves to try at each temperature level.
    moves_per_temperature = 100
    # This is the main loop, where we run until we run out of time or the temperature becomes very small:
    while time.time() - start_time < cutoff and temperature > min_temperature:
        for _ in range(moves_per_temperature):
            # Stop early if we hit the cutoff during the inner loop.
            if time.time() - start_time >= cutoff:
                break

            # Choose two positions for a 2 opt move.
            # We keep index 0 fixed so the starting city stays in front.
            i = random.randint(1, num_cities - 2)
            k = random.randint(i + 1, num_cities - 1)
            delta = compute_two_opt_delta(current_tour, i, k, dist_matrix)
            if delta < 0:
                # Here, we always accept improving moves:
                current_tour = apply_two_opt_move(current_tour, i, k)
                current_cost += delta
            else:
                # Sometimes accept worsening moves to escape local minima:
                acceptance_prob = math.exp(-delta / temperature)
                if random.random() < acceptance_prob:
                    current_tour = apply_two_opt_move(current_tour, i, k)
                    current_cost += delta

            # If we were able to improve the best cost so far, we then update the best tour accordingly:
            if current_cost < best_cost:
                best_cost = current_cost
                best_tour = list(current_tour)

        # Here we cool the temperature using a geometric schedule, as follows:
        temperature *= cooling_rate
    # Finally, we add the starting city at the end, as follows:
    best_tour_closed = list(best_tour)
    best_tour_closed.append(best_tour_closed[0])

    return best_tour_closed