"""Practical 10: Alpha-Beta pruning for a two-player game tree."""


TREE = [
    [3, 5, 6],
    [9, 1, 2],
    [0, -1, 4]
]


def alpha_beta(node, alpha, beta, maximizing, visited, pruned):
    if isinstance(node, int):
        visited.append(node)
        return node
    if maximizing:
        value = float("-inf")
        for index, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False, visited, pruned))
            alpha = max(alpha, value)
            if alpha >= beta:
                pruned.extend(node[index + 1:])
                break
        return value
    value = float("inf")
    for index, child in enumerate(node):
        value = min(value, alpha_beta(child, alpha, beta, True, visited, pruned))
        beta = min(beta, value)
        if beta <= alpha:
            pruned.extend(node[index + 1:])
            break
    return value


def main():
    visited = []
    pruned = []
    best_value = alpha_beta(TREE, float("-inf"), float("inf"), True, visited, pruned)
    print("Alpha-Beta Pruning")
    print("Game tree:", TREE)
    print("Optimal value:", best_value)
    print("Visited leaf values:", visited)
    print("Pruned leaf subtrees:", len(pruned))


if __name__ == "__main__":
    main()
