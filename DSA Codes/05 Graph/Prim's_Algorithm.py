import heapq

def prim(graph):
    visited=[False] * len(graph)
    visited[0]=True
    pq=[]
    
    for dest,weight in graph[0]:
        heapq.heappush(pq,(weight,0,dest))
    cost=0
    
    while pq:
        weight,u,v= heapq.heappop(pq)
        
        if visited[v]:
            continue
        visited[v]=True
        print(chr(65+u),"-",chr(65+v),":",weight)
        cost+=weight
        for dest,w in graph[v]:
            if not visited[dest]:
                heapq.heappush(pq,(w,v,dest))
                
    print("Total Cost:",cost)

graph=[
    [(1,2),(3,4)],
    [(0,2),(2,1)],
    [(1,1),(4,5)],
    [(0,4),(4,3)],
    [(2,5),(3,3)]
]

prim(graph)