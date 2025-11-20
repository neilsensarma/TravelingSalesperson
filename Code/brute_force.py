import math, time
from itertools import permutations

def compute_distances(route, distance_matrix):
    distance_travelled = 0.0
    for i in range(len(route)-1):
        distance_travelled+=distance_matrix[route[i]][route[i+1]]
    distance_travelled+=distance_matrix[route[-1]][route[0]] #distance between the starting city and the last city
    return distance_travelled

def brute_force_solver(dist_matrix, break_time):

    n = len(dist_matrix)
    cities = list(range(n)) 

    start_time = time.time()
    shortest_distance = math.inf
    best_route = None

    for perm in permutations(cities[1:]):
        if time.time() - start_time > break_time:
            break

        current_route = (0,) + perm

        current_distance = compute_distances(current_route, dist_matrix)

        if current_distance < shortest_distance:
            shortest_distance = current_distance
            best_route = current_route
    
    best_route = list(best_route) + [0]

    return best_route