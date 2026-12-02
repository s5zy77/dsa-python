class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj = {i: [] for i in range(vertices)}

    def add_edge(self, u, v, directed=False):
        self.adj[u].append(v)
        if not directed:
            self.adj[v].append(u)

    def bfs_iterative(self, start):
        visited = [False] * self.V
        queue = [start]
        visited[start] = True
        front = 0
        order = []

        while front < len(queue):
            u = queue[front]
            front += 1
            order.append(u)
            for v in self.adj[u]:
                if not visited[v]:
                    visited[v] = True
                    queue.append(v)
        return order

    def dfs_iterative(self, start):
        visited = [False] * self.V
        stack = [start]
        order = []

        while len(stack) > 0:
            u = stack.pop()
            if not visited[u]:
                visited[u] = True
                order.append(u)
                for i in range(len(self.adj[u]) - 1, -1, -1):
                    v = self.adj[u][i]
                    if not visited[v]:
                        stack.append(v)
        return order

    def _dfs_rec_helper(self, u, visited, order):
        visited[u] = True
        order.append(u)
        for v in self.adj[u]:
            if not visited[v]:
                self._dfs_rec_helper(v, visited, order)

    def dfs_recursive(self, start):
        visited = [False] * self.V
        order = []
        self._dfs_rec_helper(start, visited, order)
        return order


if __name__ == "__main__":
    g = Graph(5)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(1, 4)
    g.add_edge(2, 4)

    print("BFS (Iterative):", g.bfs_iterative(0))
    print("DFS (Iterative):", g.dfs_iterative(0))
    print("DFS (Recursive):", g.dfs_recursive(0))