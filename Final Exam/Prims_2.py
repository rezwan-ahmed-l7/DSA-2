
import heapq

def prim(n, edges):
    adj = [[] for _ in range(n + 1)]

    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    vis = [False] * (n + 1)
    pq = [(0, 1)]
    cost = 0

    while pq:
        w, u = heapq.heappop(pq)

        if vis[u]:
            continue

        vis[u] = True
        cost += w

        for v, wt in adj[u]:
            if not vis[v]:
                heapq.heappush(pq, (wt, v))

    if sum(vis) == n:
        print("MST Cost:", cost)
    else:
        print("Graph is disconnected")


n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter edges (u v w):")

for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

prim(n, edges)
