"""Practical 1b: A* Search Algorithm using a heuristic function."""

import heapq

weighted_graph = {
    "A": {"B": 1, "C": 4},
    "B": {"A": 1, "D": 3, "E": 2},
    "C": {"A": 4, "F": 5},
    "D": {"B": 3},
    "E": {"B": 2, "F": 1},
    "F": {"C": 5, "E": 1},
}

heuristics = {"A": 6, "B": 4, "C": 2, "D": 4, "E": 1, "F": 0}


def a_star_search(graph, h_values, start_node, goal_node):
    open_set = [(h_values[start_node], start_node, [start_node])]
    g_costs = {node: float("inf") for node in graph}
    g_costs[start_node] = 0

    while open_set:
        _, current_node, path = heapq.heappop(open_set)
        if current_node == goal_node:
            return path, g_costs[goal_node]

        for neighbor, weight in graph[current_node].items():
            tentative_g = g_costs[current_node] + weight
            if tentative_g < g_costs[neighbor]:
                g_costs[neighbor] = tentative_g
                f_cost = tentative_g + h_values[neighbor]
                heapq.heappush(open_set, (f_cost, neighbor, path + [neighbor]))

    return None, None


if __name__ == "__main__":
    print("Weighted Graph:", weighted_graph)
    print("Heuristics:", heuristics)

    start, goal = "A", "F"
    optimal_path, path_cost = a_star_search(weighted_graph, heuristics, start, goal)

    if optimal_path:
        print(f"A* Search: Optimal path from {start} to {goal}: {optimal_path}")
        print(f"Path cost: {path_cost}")
    else:
        print(f"No path found from {start} to {goal}")
