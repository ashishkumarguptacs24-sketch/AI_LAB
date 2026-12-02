
# ============================================================
#              BMS COLLEGE OF ENGINEERING
#                ARTIFICIAL INTELLIGENCE LAB
# ============================================================
#
# Name       : Ashish Kumar Gupta
# USN        : 1WA24CS063
# Experiment : Week 10 - Alpha-Beta Pruning
#
# Aim:
# To implement Alpha-Beta Pruning algorithm using Python
# and find the optimal value of the root node.
#
# ============================================================

print("=" * 60)
print("           BMS COLLEGE OF ENGINEERING")
print("             ARTIFICIAL INTELLIGENCE LAB")
print("=" * 60)

print("Name       : Ashish Kumar Gupta")
print("USN        : 1WA24CS063")
print("Experiment : Alpha-Beta Pruning")
print("=" * 60)


# Step 1: Define the game tree

game_tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]


# Step 2: Store visited and pruned nodes

visited_nodes = []
pruned_nodes = []


# Step 3: Alpha-Beta Pruning function

def alpha_beta(node, alpha, beta, maximizing, level=0):

    # Check whether the node is a leaf
    if isinstance(node, int):
        visited_nodes.append(node)
        print("  " * level, "Leaf node:", node)
        return node

    # MAX player's turn
    if maximizing:

        value = float('-inf')

        for i, child in enumerate(node):

            print("  " * level, "MAX: Exploring child", i + 1)

            child_value = alpha_beta(
                child, alpha, beta, False, level + 1
            )

            value = max(value, child_value)

            alpha = max(alpha, value)

            print("  " * level,
                  "MAX Value:", value,
                  "Alpha:", alpha,
                  "Beta:", beta)

            # Check pruning condition
            if alpha >= beta:

                print("  " * level, "MAX: PRUNING OCCURRED")

                for remaining in node[i + 1:]:
                    collect_pruned(remaining)

                break

        return value

    # MIN player's turn
    else:

        value = float('inf')

        for i, child in enumerate(node):

            print("  " * level, "MIN: Exploring child", i + 1)

            child_value = alpha_beta(
                child, alpha, beta, True, level + 1
            )

            value = min(value, child_value)

            beta = min(beta, value)

            print("  " * level,
                  "MIN Value:", value,
                  "Alpha:", alpha,
                  "Beta:", beta)

            # Check pruning condition
            if beta <= alpha:

                print("  " * level, "MIN: PRUNING OCCURRED")

                for remaining in node[i + 1:]:
                    collect_pruned(remaining)

                break

        return value


# Step 4: Collect all pruned leaf nodes

def collect_pruned(node):

    if isinstance(node, int):
        pruned_nodes.append(node)

    else:
        for child in node:
            collect_pruned(child)


# Step 5: Execute Alpha-Beta Pruning

print("\nALPHA-BETA PRUNING PROCESS")
print("-" * 60)

root_value = alpha_beta(
    game_tree,
    float('-inf'),
    float('inf'),
    True
)


# Step 6: Display the final result

print("\n" + "=" * 60)
print("                  FINAL RESULT")
print("=" * 60)

print("Root Node Value       :", root_value)

print("Optimal Path          : Root -> Left -> Left -> 10")

print("Visited Leaf Nodes    :", visited_nodes)

print("Pruned Leaf Nodes     :", pruned_nodes)

print("Total Visited Leaves  :", len(visited_nodes))

print("Total Pruned Leaves   :", len(pruned_nodes))

print("\nCONCLUSION:")
print("Alpha-Beta Pruning implemented successfully.")
print("Optimal Root Value =", root_value)

print("=" * 60)
