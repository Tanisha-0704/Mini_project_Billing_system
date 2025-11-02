
class DisjointSet:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])  # Path compression
        return self.parent[u]

    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        if rootU != rootV:
            
            if self.rank[rootU] < self.rank[rootV]:
                self.parent[rootU] = rootV
            elif self.rank[rootU] > self.rank[rootV]:
                self.parent[rootV] = rootU
            else:
                self.parent[rootV] = rootU
                self.rank[rootU] += 1
            return True
        return False


def kruskal(n, edges):
    
    edges.sort(key=lambda x: x[2])
    ds = DisjointSet(n)

    mst_cost = 0
    mst_edges = []

    for u, v, w in edges:
        if ds.union(u, v):
            mst_cost += w
            mst_edges.append((u, v, w))

    return mst_cost, mst_edges


edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]
n = 4   

mst_cost, mst_edges = kruskal(n, edges)

print("Edges in Minimum Spanning Tree:")
for u, v, w in mst_edges:
    print(f"{u} -- {v} == {w}")

print("Minimum Cost of Spanning Tree:", mst_cost)

