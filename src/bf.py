import argparse as ap
import math
from itertools import permutations

def read_file(file):
    with open(file, 'r') as f:
        data = [line.strip().split() for line in [line for line in f.read().strip().splitlines()] if line.split(" ")[0].isnumeric()]
    return data

def compute_distance(n1, n2):
    x1, y1 = float(n1[1]), float(n1[2])
    x2, y2 = float(n2[1]), float(n2[2])
    return math.sqrt((x2-x1)**2 + (y2-y1)**2) #compute euclidean distance

if __name__ == '__main__':
    parser = ap.ArgumentParser()
    parser.add_argument('-i')
    parser.add_argument('-t')
    
    args = parser.parse_args()
    input_file, time = args.i, args.t
    data = read_file(input_file)
    city_ids = [id[0] for id in data]
    matrix = {c1: {c2: 0.0 for c2 in city_ids} for c1 in city_ids}
    for i in range(len(data)-1):
        for j in range(i+1, len(data)):
            n1, n2 = data[i], data[j]
            city1, city2 = n1[0], n2[0]
            distance = compute_distance(n1, n2)
            matrix[city1][city2] = distance
            matrix[city2][city1] = distance
    print(matrix)
        