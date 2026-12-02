
def bellman_ford(n, edges):
    dist = [float('inf')] * (n + 1)
    dist[1] = 0

    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            print("Negative Cycle Detected")
            return

    print("Shortest Distance:", dist[1:])


n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter directed edges (u v w):")

for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

bellman_ford(n, edges)
