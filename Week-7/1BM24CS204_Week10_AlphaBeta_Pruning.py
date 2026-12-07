
def alphabeta(node, depth, alpha, beta, maximizing):
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for child in node:
            value = max(value, alphabeta(child, depth + 1,
                                         alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                print("Pruned subtree:", node[node.index(child) + 1:])
                break

        return value

    else:
        value = float('inf')

        for child in node:
            value = min(value, alphabeta(child, depth + 1,
                                         alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                print("Pruned subtree:", node[node.index(child) + 1:])
                break

        return value


# Given game tree
tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

result = alphabeta(tree, 0, float('-inf'), float('inf'), True)

print("Final value of MAX node:", result)
