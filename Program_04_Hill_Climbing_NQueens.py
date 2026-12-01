"""Practical 4: Solve the N-Queens problem using hill climbing."""

import random


def count_conflicts(state):
    conflicts = 0
    for col1 in range(len(state)):
        for col2 in range(col1 + 1, len(state)):
            if state[col1] == state[col2] or abs(state[col1] - state[col2]) == abs(col1 - col2):
                conflicts += 1
    return conflicts


def hill_climbing_n_queens(n=8, restarts=300, max_steps=200, seed=42):
    rng = random.Random(seed)
    best_state = None
    best_score = float("inf")
    for _ in range(restarts):
        state = [rng.randrange(n) for _ in range(n)]
        sideways_moves = 0
        for _ in range(max_steps):
            score = count_conflicts(state)
            if score < best_score:
                best_state, best_score = state[:], score
            if score == 0:
                return state
            neighbors = []
            best_neighbor_score = float("inf")
            for col in range(n):
                original = state[col]
                for row in range(n):
                    if row == original:
                        continue
                    state[col] = row
                    value = count_conflicts(state)
                    if value < best_neighbor_score:
                        best_neighbor_score = value
                        neighbors = [(col, row)]
                    elif value == best_neighbor_score:
                        neighbors.append((col, row))
                state[col] = original
            if best_neighbor_score > score or (best_neighbor_score == score and sideways_moves >= 40):
                break
            col, row = rng.choice(neighbors)
            state[col] = row
            if best_neighbor_score == score:
                sideways_moves += 1
            else:
                sideways_moves = 0
    return best_state


def print_board(state):
    n = len(state)
    for row in range(n):
        print(" ".join("Q" if state[col] == row else "." for col in range(n)))


def main():
    solution = hill_climbing_n_queens()
    print("Hill Climbing - 8 Queens")
    print("Solution:")
    print_board(solution)
    print("Queen positions (row per column):", solution)
    print("Number of conflicts:", count_conflicts(solution))


if __name__ == "__main__":
    main()
