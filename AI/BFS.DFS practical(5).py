
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])

    print("BFS:", visited)

bfs('A')


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def dfs(node, visited):
    visited.append(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(neighbour, visited)

visited = []
dfs('A', visited)

print("DFS:", visited)


from collections import deque

graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1],
    4: [2, 5],
    5: [2, 4]
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            queue.extend(
                n for n in graph[node]
                if n not in visited
            )

    print("BFS:", visited)

bfs(1)


graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1],
    4: [2, 5],
    5: [2, 4]
}

def dfs(node, visited):
    visited.append(node)

    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)

visited = []
dfs(1, visited)

print("DFS:", visited)


from collections import deque

graph = {
    1: [2, 7],
    2: [1, 3, 6],
    3: [2, 4, 5],
    4: [3],
    5: [3],
    6: [2],
    7: [1, 8, 10],
    8: [7, 9],
    9: [8],
    10: [7]
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            queue.extend(
                n for n in graph[node]
                if n not in visited
            )

    print("BFS:", visited)

bfs(1)


graph = {
    1: [2, 7],
    2: [1, 3, 6],
    3: [2, 4, 5],
    4: [3],
    5: [3],
    6: [2],
    7: [1, 8, 10],
    8: [7, 9],
    9: [8],
    10: [7]
}

def dfs(node, visited):
    visited.append(node)

    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)

visited = []
dfs(1, visited)

print("DFS:", visited)


from collections import deque

graph = {
    1: [2, 3],
    2: [1, 5, 6],
    3: [1, 7, 4],
    4: [3, 8],
    5: [2],
    6: [2],
    7: [3, 8],
    8: [7, 4]
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            queue.extend(
                n for n in graph[node]
                if n not in visited
            )

    print("BFS:", visited)

bfs(1)


graph = {
    1: [2, 3],
    2: [1, 5, 6],
    3: [1, 7, 4],
    4: [3, 8],
    5: [2],
    6: [2],
    7: [3, 8],
    8: [7, 4]
}

def dfs(node, visited):
    visited.append(node)

    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)

visited = []
dfs(1, visited)

print("DFS:", visited)


from collections import deque

graph = {
    0: [1],
    1: [3],
    2: [1],
    3: [2, 4],
    4: [5],
    5: [7],
    6: [4],
    7: [6]
}

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            queue.extend(
                n for n in graph[node]
                if n not in visited
            )

    print("BFS:", visited)

bfs(0)


graph = {
    0: [1],
    1: [3],
    2: [1],
    3: [4, 2],
    4: [5],
    5: [7],
    6: [4],
    7: [6]
}

def dfs(node, visited):
    visited.append(node)

    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)

visited = []
dfs(0, visited)

print("DFS:", visited)


