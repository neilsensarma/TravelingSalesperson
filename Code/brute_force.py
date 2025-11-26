'''
this is the solver that implements the brute force algorithm for TSP.
'''

import math, time
from itertools import permutations

def compute_distances(route, distance_matrix):
    '''
    route: current tour that the salesperson can take
    distance_matrix: matrix that contains the pairwise distances between each city
    '''
    #initialize the distance traveled by the salesperson
    distance_travelled = 0.0 
    
    #this loops over the whole route and adds the distance between the consecutive cities
    for i in range(len(route)-1):
        distance_travelled+=distance_matrix[route[i]][route[i+1]]
    distance_travelled+=distance_matrix[route[-1]][route[0]] #distance between the starting city and the last city
    return distance_travelled 

def brute_force_solver(dist_matrix, break_time, start_time):

    n = len(dist_matrix) #get the total number of cities
    cities = list(range(n)) 

    shortest_distance = math.inf #initialise the shortest distance (infinity)
    best_route = None #initialise our final best route

    #since this is brute force approach, we are looping over every possible permutation 
    #of the city tour that the salesperson can take
    #and then checking if the distance of the current route is less than the shortest distance till then

    for perm in permutations(cities[1:]): 
        if time.time() - start_time > break_time: #break the code if it exceeds the time limit
            break

        current_route = (0,) + perm #current permutation of the tour

        current_distance = compute_distances(current_route, dist_matrix) #compute the total distance that the salesperson will have to travel in this tour

        if current_distance < shortest_distance: #check if the current distance is larger than the shortest distance found till then
            shortest_distance = current_distance #store if current tour has the shortest distance
            best_route = current_route #store the tour itself
    
    best_route = list(best_route) + [0] #we have taken the city 0 to be the starting city for every tour so just close the loop

    return best_route