# def knapsack(capacity, weights, values, total_items):
#     if total_items == 0 or capacity == 0:
#         return 0
#     if weights[total_items - 1] > capacity:
#         return knapsack(capacity, weights, values, total_items - 1)
#     else:
#         # (a) Include item → Add its value + solve for reduced capacity
#         include_item = values[total_items - 1] + knapsack(
#             capacity - weights[total_items - 1],
#             weights,
#             values,
#             total_items - 1
#         )
#         exclude_item = knapsack(capacity, weights, values, total_items - 1)
#         return max(include_item, exclude_item)
    
# values = [60, 100, 120,130]    # Value (profit) of each item
# weights = [10, 20, 30,40]     # Weight of each item
# capacity = 50              # Maximum weight bag can carry
# total_items = len(values)  # Number of items
# max_value = knapsack(capacity, weights, values, total_items)
# print("Maximum value that can be carried in the Knapsack =", max_value)

INF=99999
def floyd_warshall(graph):
    # Number of vertices in the graph
    n = len(graph)

    # Step 3: Create a copy of the graph to store distances
    distance = [row[:] for row in graph]

    # Step 4: Loop through all possible intermediate vertices (k)
    for k in range(n):
        # Step 5: Loop through all pairs of source (i) and destination (j)
        for i in range(n):
            for j in range(n):
                # If going through vertex k gives a shorter path, update it
                if distance[i][j] > distance[i][k] + distance[k][j]:
                    distance[i][j] = distance[i][k] + distance[k][j]

    # Step 6: Print the final shortest distance matrix
    print("\nAll-Pairs Shortest Path Matrix:")
    for i in range(n):
        for j in range(n):
            if distance[i][j] == INF:
                print("INF", end="\t")
            else:
                print(distance[i][j], end="\t")
        print()

# Step 7: Define the graph as an adjacency matrix
# Example: 4 vertices (0, 1, 2, 3)
graph = [
    [0,   5,  INF, 10],
    [INF, 0,   3,  INF],
    [INF, INF, 0,   1],
    [INF, INF, INF, 0]
]

# Step 8: Call the function
floyd_warshall(graph)


 




