
# Breadth First Search (BFS)

from collections import deque

# Create graph
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

# Enter edges
e = int(input("Enter number of edges: "))

for i in range(e):
    u = input("Enter starting node: ")
    v = input("Enter ending node: ")

    graph[u].append(v)
    graph[v].append(u)

# BFS Function
def bfs(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    print("BFS Traversal:")

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

# Get starting node
start = input("\nEnter starting node: ")

# Perform BFS
bfs(graph, start)
