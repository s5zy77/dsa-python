class DisjointSet:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


def kruskal_mst(vertices, edges):
    sorted_edges = edges[:]
    n = len(sorted_edges)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if sorted_edges[j][2] > sorted_edges[j + 1][2]:
                sorted_edges[j], sorted_edges[j + 1] = sorted_edges[j + 1], sorted_edges[j]

    ds = DisjointSet(vertices)
    mst = []
    total_cost = 0

    for u, v, w in sorted_edges:
        if ds.union(u, v):
            mst.append((u, v, w))
            total_cost += w

    return mst, total_cost


def prim_mst(vertices, adj_matrix):
    INF = 10**9
    selected = [False] * vertices
    selected[0] = True
    mst = []
    total_cost = 0

    for _ in range(vertices - 1):
        min_w = INF
        x = y = 0
        for i in range(vertices):
            if selected[i]:
                for j in range(vertices):
                    if not selected[j] and adj_matrix[i][j] != 0:
                        if adj_matrix[i][j] < min_w:
                            min_w = adj_matrix[i][j]
                            x, y = i, j
        mst.append((x, y, adj_matrix[x][y]))
        total_cost += adj_matrix[x][y]
        selected[y] = True

    return mst, total_cost


if __name__ == "__main__":
    edges = [
        (0, 1, 2),
        (0, 3, 6),
        (1, 2, 3),
        (1, 3, 8),
        (1, 4, 5),
        (2, 4, 7),
        (3, 4, 9),
    ]
    matrix = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0],
    ]

    k_mst, k_cost = kruskal_mst(5, edges)
    p_mst, p_cost = prim_mst(5, matrix)
    print("Kruskal MST:", k_mst, "Cost:", k_cost)
    print("Prim MST:   ", p_mst, "Cost:", p_cost)