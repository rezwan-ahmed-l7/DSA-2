
import heapq
from collections import defaultdict

def prim(n, edges):
    adj = defaultdict(list)

    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    visited = [False] * (n + 1)
    pq = [(0, 1)]
    total_cost = 0
    count = 0

    while pq:
        weight, node = heapq.heappop(pq)

        if visited[node]:
            continue

        visited[node] = True
        total_cost += weight
        count += 1

        for neighbor, w in adj[node]:
            if not visited[neighbor]:
                heapq.heappush(pq, (w, neighbor))

    if count != n:
        print("MST does not exist (Graph is disconnected)")
    else:
        print("Minimum Spanning Tree Cost:", total_cost)


# User Input
n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter the edges (u v w):")

for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

prim(n, edges)