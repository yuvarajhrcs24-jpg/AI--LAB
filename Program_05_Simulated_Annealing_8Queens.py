"""Practical 5: Solve the 8-Queens problem using simulated annealing."""

import math
import random


def energy(state):
    conflicts = 0
    for c1 in range(len(state)):
        for c2 in range(c1 + 1, len(state)):
            if state[c1] == state[c2] or abs(state[c1] - state[c2]) == c2 - c1:
                conflicts += 1
    return conflicts


def simulated_annealing(n=8, seed=7, restarts=100):
    rng = random.Random(seed)
    best_state = None
    best_energy = float("inf")
    for _ in range(restarts):
        current = [rng.randrange(n) for _ in range(n)]
        current_energy = energy(current)
        temperature = 10.0
        steps = 0
        while temperature > 0.01 and steps < 20000:
            if current_energy == 0:
                return current
            column = rng.randrange(n)
            new_row = rng.randrange(n - 1)
            if new_row >= current[column]:
                new_row += 1
            neighbor = current[:]
            neighbor[column] = new_row
            neighbor_energy = energy(neighbor)
            delta = neighbor_energy - current_energy
            if delta < 0 or rng.random() < math.exp(-delta / temperature):
                current, current_energy = neighbor, neighbor_energy
            if current_energy < best_energy:
                best_state, best_energy = current[:], current_energy
            temperature *= 0.995
            steps += 1
        if current_energy == 0:
            return current
    return best_state


def print_board(state):
    n = len(state)
    for row in range(n):
        print(" ".join("Q" if state[col] == row else "." for col in range(n)))


def main():
    solution = simulated_annealing()
    print("Simulated Annealing - 8 Queens")
    print("Solution:")
    print_board(solution)
    print("Queen positions (row per column):", solution)
    print("Number of conflicts:", energy(solution))


if __name__ == "__main__":
    main()
