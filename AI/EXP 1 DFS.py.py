
# Depth First Search (DFS)
# Graph using manual input

graph = {}

# Get number of nodes
n = int(input("Enter number of nodes: "))

# Enter node names
for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

# Get number of edges
e = int(input("Enter number of edges: "))

# Enter connections
for i in range(e):
    u = input("Enter starting node: ")
    v = input("Enter ending node: ")

    graph[u].append(v)
    graph[v].append(u)

# DFS Function
def dfs(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)

# Get starting node
start = input("\nEnter starting node: ")

# Perform DFS
print("DFS Traversal:")
visited = set()
dfs(graph, start, visited)
