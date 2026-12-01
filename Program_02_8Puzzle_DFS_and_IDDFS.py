"""Practical 2: Solve the 8-puzzle using DFS and demonstrate IDDFS."""

from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 5, 6, 0, 7, 8)


def puzzle_neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc, move in ((-1, 0, "Up"), (1, 0, "Down"),
                         (0, -1, "Left"), (0, 1, "Right")):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_blank = nr * 3 + nc
            child = list(state)
            child[blank], child[new_blank] = child[new_blank], child[blank]
            yield tuple(child), move


def depth_first_search(start, goal, max_depth=30):
    stack = [(start, [start], [])]
    visited = set()
    while stack:
        state, path, moves = stack.pop()
        if state == goal:
            return path, moves
        if state in visited or len(moves) >= max_depth:
            continue
        visited.add(state)
        children = list(puzzle_neighbors(state))
        for child, move in children:
            if child not in visited:
                stack.append((child, path + [child], moves + [move]))
    return None, None


def print_puzzle_path(path, moves):
    if path is None:
        print("No solution found within the depth limit.")
        return
    print(f"Solution found in {len(moves)} moves: {' -> '.join(moves)}")
    for index, state in enumerate(path):
        print(f"State {index}:")
        for row in range(3):
            print(*state[row * 3:(row + 1) * 3])


def depth_limited_search(graph, node, goal, limit, path):
    if node == goal:
        return path
    if limit == 0:
        return None
    for neighbor in graph.get(node, []):
        if neighbor not in path:
            result = depth_limited_search(graph, neighbor, goal, limit - 1, path + [neighbor])
            if result:
                return result
    return None


def iterative_deepening_search(graph, start, goal, max_depth=20):
    for depth in range(max_depth + 1):
        print(f"Searching with depth limit {depth}")
        result = depth_limited_search(graph, start, goal, depth, [start])
        if result:
            return result, depth
    return None, None


def main():
    print("1. 8-Puzzle using Depth First Search")
    print("2. Iterative Deepening Search")
    choice = input("Select program (1/2): ").strip()
    if choice == "1":
        path, moves = depth_first_search(START, GOAL)
        print_puzzle_path(path, moves)
    elif choice == "2":
        graph = {"S": ["A", "B"], "A": ["C", "D"],
                 "B": ["E"], "C": [], "D": ["G"], "E": ["G"], "G": []}
        path, depth = iterative_deepening_search(graph, "S", "G")
        print("Path:", " -> ".join(path) if path else "Not found")
        print("Depth:", depth)
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
