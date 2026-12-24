# Name: Piyush Kumar, ERP: 10965

# Experiment 24: Alpha-Beta Pruning in Game Tree

tree = [
    [3, 5, 6],
    [9, 1, 2],
    [0, -1, 4],
    [5, 2, 7]
]

# Plain Min-Max Algorithm
def minimax(depth, node):
    global count1
    count1 += 1
    if depth == 2:
        return tree[node // 3][node % 3]
    values = [
        minimax(depth + 1, node * 3 + i)
        for i in range(3)
    ]
    if depth == 0:
        return max(values)
    return min(values)

# Alpha-Beta Pruning Algorithm
def alphabeta(depth, node, alpha, beta):
    global count2
    count2 += 1
    if depth == 2:
        return tree[node // 3][node % 3]
    if depth == 0:
        best = -float("inf")
        for i in range(3):
            value = alphabeta(
                depth + 1, node * 3 + i, alpha, beta
            )
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = float("inf")
        for i in range(3):
            value = alphabeta(
                depth + 1, node * 3 + i, alpha, beta
            )
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break
        return best

# Main Program
count1 = 0
count2 = 0
result1 = minimax(0, 0)
result2 = alphabeta(0, 0, -float("inf"), float("inf"))
print("Min-Max Result:", result1)
print("Alpha-Beta Result:", result2)
print("Nodes visited by Min-Max:", count1)
print("Nodes visited by Alpha-Beta:", count2)
