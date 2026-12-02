
import heapq
from collections import defaultdict

def dijkstra(n, edges):
    adj = defaultdict(list)

    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    dist = [float('inf')] * (n + 1)
    dist[1] = 0

    pq = [(0, 1)]

    while pq:
        d, node = heapq.heappop(pq)

        if d > dist[node]:
            continue

        for neighbor, w in adj[node]:
            new_dist = d + w

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    print("Shortest distances from source 1:")

    for i in range(1, n + 1):
        if dist[i] == float('inf'):
            print(i, ":", "INF")
        else:
            print(i, ":", dist[i])


# User Input
n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter the edges (u v w):")

for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

dijkstra(n, edges)