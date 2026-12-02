
import heapq

def dijkstra(n, edges):
    adj = [[] for _ in range(n + 1)]

    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    dist = [float('inf')] * (n + 1)
    dist[1] = 0
    pq = [(0, 1)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    print("Shortest Distance:", dist[1:])


n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter edges (u v w):")

for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

dijkstra(n, edges)
