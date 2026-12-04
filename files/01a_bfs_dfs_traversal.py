"""Practical 1a: BFS and DFS graph traversal and path comparison."""

from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def bfs(graph_adj, start_node):
    visited = set()
    queue = deque([start_node])
    traversal_path = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            traversal_path.append(node)
            for neighbor in graph_adj[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return traversal_path


def dfs(graph_adj, start_node):
    visited = set()
    stack = [start_node]
    traversal_path = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            traversal_path.append(node)
            # Push neighbors in reverse sorted order so leftmost node pops first.
            for neighbor in sorted(graph_adj[node], reverse=True):
                if neighbor not in visited:
                    stack.append(neighbor)

    return traversal_path


if __name__ == "__main__":
    start = "A"
    print("Defined Graph:", graph)

    bfs_path = bfs(graph, start)
    dfs_path = dfs(graph, start)

    print(f"BFS Traversal starting from node {start}: {bfs_path}")
    print(f"DFS Traversal starting from node {start}: {dfs_path}")
    print("\n=== COMPARISON ===")
    print(f"BFS (level-by-level) : {' -> '.join(bfs_path)}")
    print(f"DFS (depth-first)    : {' -> '.join(dfs_path)}")
