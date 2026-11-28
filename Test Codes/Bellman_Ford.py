def bellman_ford(graph, num_vertices, source):
    INF = float('inf')

    dist = [INF] * num_vertices
    dist[source] = 0

    # edges list: (u, v, weight)
    edges = []
    for u in graph:
        for v, w in graph[u]:
            edges.append((u, v, w))

    # Relax all edges (V - 1) times
    for _ in range(num_vertices - 1):
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Check for negative-weight cycles
    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            print("Graph contains a negative-weight cycle")
            return None

    return dist


graph = {
    0: [(1, 4), (2, 5)],
    1: [(2, -3)],
    2: [(3, 2)],
    3: []
}

num_vertices = 4
source = 0

dist = bellman_ford(graph, num_vertices, source)

if dist is not None:
    print("Vertex\tDistance from source", source)
    for i, d in enumerate(dist):
        print(f"{chr(i + 65)}\t{d}")