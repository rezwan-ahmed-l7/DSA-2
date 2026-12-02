from collections import defaultdict

def dfs(n, edges):
    adj = defaultdict(list)

    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * (n + 1)

    def dfs(s):
        if visited[s]:
            return
        visited[s] = True
        print(s, end=" ")
        for i in adj[s]:
            dfs(i)

    print("DFS Traversal:", end=" ")
    dfs(1)


# Input
n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter the edges (u v):")
for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))

dfs(n, edges)