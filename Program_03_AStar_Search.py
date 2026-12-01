"""Practical 3: A* search algorithm."""

import heapq
from itertools import count


def a_star_search(graph, heuristic, start, goal):
    sequence = count()
    frontier = [(heuristic[start], 0, next(sequence), start, [start])]
    best_cost = {start: 0}
    while frontier:
        _, cost, _, node, path = heapq.heappop(frontier)
        if node == goal:
            return path, cost
        if cost != best_cost.get(node):
            continue
        for neighbor, edge_cost in graph.get(node, {}).items():
            new_cost = cost + edge_cost
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                priority = new_cost + heuristic.get(neighbor, 0)
                heapq.heappush(frontier, (priority, new_cost, next(sequence),
                                          neighbor, path + [neighbor]))
    return None, float("inf")


def main():
    graph = {
        "S": {"A": 1, "B": 4},
        "A": {"C": 2, "G": 7},
        "B": {"G": 3},
        "C": {"G": 2},
        "G": {}
    }
    heuristic = {"S": 5, "A": 4, "B": 3, "C": 2, "G": 0}
    path, cost = a_star_search(graph, heuristic, "S", "G")
    print("A* Search")
    print("Start: S")
    print("Goal: G")
    print("Optimal path:", " -> ".join(path) if path else "Not found")
    print("Total path cost:", cost)


if __name__ == "__main__":
    main()
