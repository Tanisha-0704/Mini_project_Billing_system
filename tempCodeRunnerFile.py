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