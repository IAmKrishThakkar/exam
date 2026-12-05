graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# BFS
queue = ['A']
bfs = []

while queue:
    n = queue.pop(0)
    if n not in bfs:
        bfs.append(n)
        queue += graph[n]

print("BFS:", bfs)

# DFS
stack = ['A']
dfs = []

while stack:
    n = stack.pop()
    if n not in dfs:
        dfs.append(n)
        stack += graph[n]

print("DFS:", dfs)
