import heapq

def mst_prim(dist, r=0):
    n = len(dist)
    in_mst = [False] * n
    parent = [None] * n
    key = [float('inf')] * n
    key[r] = 0
    Q = [(key[r], r)]
    T = [[] for _ in range(n)]
    
    while Q:
        _, u = heapq.heappop(Q)
        if in_mst[u]:
            continue
        in_mst[u] = True

        if parent[u] is not None:
            T[parent[u]].append(u)
            T[u].append(parent[u])

        for v in range(n):
            if not in_mst[v] and dist[u][v] < key[v]:
                key[v] = dist[u][v]
                parent[v] = u
                heapq.heappush(Q, (key[v], v))

    return T       

def preorder_walk(T, r=0):
    n = len(T)
    visited = [False] * n
    stack = [r]
    H = []

    while stack:
        u = stack.pop()
        if not visited[u]:
            visited[u] = True
            H.append(u)

            for v in T[u]:
                if not visited[v]:
                    stack.append(v)

    return H

def approx_solver(dist_matrix):
    T = mst_prim(dist_matrix)
    H = preorder_walk(T)

    H.append(H[0])

    total_cost = sum(dist_matrix[H[i]][H[i+1]] for i in range(len(H)-1))

    return total_cost, H