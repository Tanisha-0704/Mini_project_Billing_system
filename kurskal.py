import networkx as nx
import matplotlib.pyplot as plt
class DisjointSet:
    """A data structure to manage disjoint sets, used for cycle detection."""

    def _init_(self, vertices):
        self.parent = {v: v for v in vertices} #every vertex starts in its own separate set Time complexity: O(V),

    def find(self, i):
        """Finds the root of the set containing element i with path compression."""
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])  #Time complexity: Nearly O(1)
        return self.parent[i]

    def union(self, i, j): #find parent
        """Merges the sets of elements i and j. Returns True if a union occurred."""
        root_i = self.find(i)
        root_j = self.find(j) #i=j no cycle
        if root_i != root_j:
            self.parent[root_j] = root_i
            return True
        return False #parent same false, othervise true


def kruskal_mst(vertices, edges):
    mst = []
    mst_cost = 0

    # 1. Sort all edges by weight in ascending order
    edges.sort(key=lambda item: item[2]) #Time complexity: O(E log E),

    # 2. Initialize the Disjoint Set Union (DSU) data structure
    ds = DisjointSet(vertices) #Time complexity: O(V).

    edge_count = 0

    # 3. Iterate through sorted edges and add them to the MST
    for u, v, weight in edges:
        if edge_count == len(vertices) - 1:
            break

        if ds.union(u, v):
            mst.append((u, v, weight)) #u,v same component  not then add w
            mst_cost += weight
            edge_count += 1

    return mst, mst_cost


def plot_graph(edges, vertices, title, mst_edges=None):

    G = nx.Graph()
    G.add_nodes_from(vertices)

    if not mst_edges:
        G.add_weighted_edges_from(edges)
    else:
        G.add_weighted_edges_from(mst_edges)

    pos = nx.spring_layout(G)

    plt.figure(figsize=(8, 6))
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='skyblue')

    if mst_edges:
        all_edges_tuples = [(u, v) for u, v, w in edges]
        mst_edges_tuples = [(u, v) for u, v, w in mst_edges]

        nx.draw_networkx_edges(G, pos, edgelist=all_edges_tuples, width=1, alpha=0.5, edge_color='gray')
        nx.draw_networkx_edges(G, pos, edgelist=mst_edges_tuples, width=3, edge_color='red')
    else:
        nx.draw_networkx_edges(G, pos, width=2, edge_color='gray')

    nx.draw_networkx_labels(G, pos, font_size=16, font_family='sans-serif')

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red' if not mst_edges else 'black')

    plt.title(title)
    plt.axis('off')
    plt.show()


if _name_ == "_main_":
    # Define the graph
    graph_vertices = ['A', 'B', 'C', 'D', 'E']
    graph_edges = [
        ('A', 'B', 2), ('A', 'C', 3), ('B', 'C', 4),
        ('B', 'D', 1), ('C', 'D', 5), ('C', 'E', 6),
        ('D', 'E', 7)
    ]

    # Find the MST
    mst_edges, total_cost = kruskal_mst(graph_vertices, graph_edges)

    print("Edges in the Minimum Cost Spanning Tree:")
    for u, v, weight in mst_edges:
        print(f"({u}, {v}) - Weight: {weight}")

    print(f"\nTotal Minimum Cost: {total_cost}")

    # Plot the original graph
    # This will not produce a visual output in this environment.
    plot_graph(graph_edges, graph_vertices, "Original Weighted Graph")

    # Plot the MST
    # This will not produce a visual output in this environment.
    plot_graph(graph_edges, graph_vertices, "Minimum Spanning Tree", mst_edges)