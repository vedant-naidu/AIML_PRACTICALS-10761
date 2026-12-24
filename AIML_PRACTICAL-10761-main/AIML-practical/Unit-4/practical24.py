
# Alpha-Beta Pruning vs Min-Max Algorithm

# Given game tree (leaf nodes contain scores)
tree = [
    [3, 5, 6],
    [9, 1, 2],
    [0, -1, 4],
    [7, 5, 8]
]

# Count nodes evaluated
minimax_count = 0
alpha_beta_count = 0

# Plain Min-Max Algorithm
def minimax(node, maximizing):
    global minimax_count

    if not isinstance(node, list):
        minimax_count += 1
        return node

    if maximizing:
        best = float('-inf')

        for child in node:
            value = minimax(child, False)
            best = max(best, value)

        return best

    else:
        best = float('inf')

        for child in node:
            value = minimax(child, True)
            best = min(best, value)

        return best


# Alpha-Beta Pruning Algorithm
def alpha_beta(node, alpha, beta, maximizing):
    global alpha_beta_count

    if not isinstance(node, list):
        alpha_beta_count += 1
        return node

    if maximizing:
        best = float('-inf')

        for child in node:
            value = alpha_beta(child, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            # Pruning condition
            if alpha >= beta:
                break

        return best

    else:
        best = float('inf')

        for child in node:
            value = alpha_beta(child, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            # Pruning condition
            if alpha >= beta:
                break

        return best


# Execute Min-Max
minimax_result = minimax(tree, True)

# Execute Alpha-Beta Pruning
alpha_beta_result = alpha_beta(
    tree, float('-inf'), float('inf'), True
)

# Display results
print("Min-Max Result:", minimax_result)
print("Alpha-Beta Result:", alpha_beta_result)

print("\nNodes Evaluated:")
print("Min-Max:", minimax_count)
print("Alpha-Beta:", alpha_beta_count)

print("\nNodes Pruned:",
      minimax_count - alpha_beta_count)
