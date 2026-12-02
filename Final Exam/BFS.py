from collections import defaultdict, deque

def bfs(n, edges):
    adj = defaultdict(list)

    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    q = deque()
    start = 1

    q.append(start)
    visited = [False] * (n + 1)
    visited[start] = True

    print("BFS Traversal:", end=" ")
    while q:
        s = q.popleft()
        print(s, end=" ")

        for u in adj[s]:
            if not visited[u]:
                visited[u] = True
                q.append(u)


# Input
n = int(input("Enter number of nodes: "))
e = int(input("Enter number of edges: "))

edges = []
print("Enter the edges (u v):")
for _ in range(e):
    u, v = map(int, input().split())
    edges.append((u, v))

bfs(n, edges)