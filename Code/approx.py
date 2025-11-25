"""
approx.py
----------
Implements the 2-approximation algorithm for the Metric Traveling Salesman Problem based on:

    1. Building a Minimum Spanning Tree (MST) using Prim's Algorithm
    2. Performing a preorder walk of the MST to generate an approximate tour
    3. Returning the resulting Hamiltonian cycle (ending at the start city)

This algorithm guarantees a tour whose total cost is at most 2×OPT for metric TSP instances.
All indices are 0-based internally. The returned tour is a cycle: [0, x, y, ..., 0].
"""

import heapq

def mst_prim(dist, r=0):
    """
    Construct a Minimum Spanning Tree (MST) using Prim's algorithm.

    Parameters
    ----------
    dist : 2D list
        The full distance matrix for the TSP
    r : int
        The root node from which Prim's algorithm starts (default = 0).

    Returns
    -------
    T : list of lists
        An adjacency list representation of the MST.
        T[u] contains all nodes directly connected to u in the MST.
    """
    n = len(dist)
    in_mst = [False] * n      # Tracks whether each node has been added to the MST
    parent = [None] * n       # Stores each node's parent in the MST
    key = [float('inf')] * n  # Minimum weight edge that connects node to MST
    key[r] = 0

    # Priority queue of (key, node) pairs
    Q = [(key[r], r)]

    # Initialize empty adjacency list for the MST
    T = [[] for _ in range(n)]
    
    while Q:
        # Extract node with minimal key
        _, u = heapq.heappop(Q)
        if in_mst[u]:
            continue
        in_mst[u] = True

        # If u has a parent, add undirected MST edge
        if parent[u] is not None:
            T[parent[u]].append(u)
            T[u].append(parent[u])

        # Relax edges from u to every other node v
        for v in range(n):
            if not in_mst[v] and dist[u][v] < key[v]:
                key[v] = dist[u][v]
                parent[v] = u
                heapq.heappush(Q, (key[v], v))

    return T       

def preorder_walk(T, r=0):
    """
    Perform a preorder DFS traversal on the MST to generate a TSP tour.

    Parameters
    ----------
    T : list of lists
        Adjacency list representation of the MST.
    r : int
        Root node for the DFS traversal (default = 0).

    Returns
    -------
    H : list
        The preorder walk: a permutation of all nodes visited exactly once.
    """
    n = len(T)
    visited = [False] * n
    stack = [r]
    H = []

    while stack:
        u = stack.pop()
        if not visited[u]:
            visited[u] = True
            H.append(u)

            # Add neighbors to stack (they will be visited if unvisited)
            for v in T[u]:
                if not visited[v]:
                    stack.append(v)

    return H

def approx_solver(dist_matrix):
    """
    Compute a 2-approximation TSP tour.

    Steps:
      1. Build an MST using Prim's algorithm.
      2. Take a preorder traversal of the MST.
      3. Append the starting city again to form a full tour (cycle).

    Parameters
    ----------
    dist_matrix : 2D list
        Full TSP distance matrix.

    Returns
    -------
    tour : list
        A complete Hamiltonian cycle, in 0-based indexing.
        Format: [0, x, y, ..., 0]
    """
    # Build MST
    T = mst_prim(dist_matrix)
    
    # Preorder traversal of the MST
    H = preorder_walk(T)

    # Close the cycle by returning to the start
    H.append(H[0])

    return H