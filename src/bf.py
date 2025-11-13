import argparse as ap
import math, time, os
from itertools import permutations

def read_file(file):
    with open(file, 'r') as f:
        data = [line.strip().split() for line in [line for line in f.read().strip().splitlines()] if line.split(" ")[0].isnumeric()]
    return data

def compute_distances(route, distance_matrix):
    distance_travelled = 0.0
    for i in range(len(route)-1):
        distance_travelled+=distance_matrix[route[i]][route[i+1]]
    distance_travelled+=distance_matrix[route[-1]][route[0]] #distance between the starting city and the last city
    return distance_travelled

def compute_euclidean_distance(n1, n2):
    x1, y1 = float(n1[1]), float(n1[2])
    x2, y2 = float(n2[1]), float(n2[2])
    return round(math.sqrt((x2-x1)**2 + (y2-y1)**2))

if __name__ == '__main__':
    parser = ap.ArgumentParser()
    parser.add_argument('-i')
    parser.add_argument('-t', type=float)
    args = parser.parse_args()
    input_file, break_time = args.i, args.t
    instance = os.path.basename(input_file).split('.')[0]
    start_time = time.time()
    
    data = read_file(input_file)
    city_ids = [id[0] for id in data]
    matrix = {c1: {c2: 0.0 for c2 in city_ids} for c1 in city_ids}
    
    for i in range(len(data)-1):
        for j in range(i+1, len(data)):
            n1, n2 = data[i], data[j]
            city1, city2 = n1[0], n2[0]
            distance = compute_euclidean_distance(n1, n2)
            matrix[city1][city2] = distance
            matrix[city2][city1] = distance
            
    shortest_distance = math.inf
    best_route = None
    for i, perm in enumerate(permutations(city_ids[1:])):
        if time.time() - start_time > break_time:
            break
        current_route = ['1'] + list(perm)
        current_distance = compute_distances(current_route, matrix)
        if current_distance < shortest_distance:
            shortest_distance = current_distance
            best_route = current_route
    final_distance = shortest_distance
    final_route = best_route + ['1'] #close the loop
    with open(f'{instance}.BF.sol', 'w') as f:
        f.write(",".join(final_route)+'\n')
        f.write(str(final_distance))
        