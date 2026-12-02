def dijkstra(vertices, adj_matrix, src):
    INF = 10**9
    dist = [INF] * vertices
    visited = [False] * vertices
    dist[src] = 0

    for _ in range(vertices):
        u = -1
        min_d = INF
        for i in range(vertices):
            if not visited[i] and dist[i] < min_d:
                min_d = dist[i]
                u = i
        if u == -1:
            break
        visited[u] = True
        for v in range(vertices):
            if adj_matrix[u][v] > 0 and not visited[v]:
                if dist[u] + adj_matrix[u][v] < dist[v]:
                    dist[v] = dist[u] + adj_matrix[u][v]

    return dist


def floyd_warshall(vertices, dist_matrix):
    dist = [row[:] for row in dist_matrix]
    for k in range(vertices):
        for i in range(vertices):
            for j in range(vertices):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    graph = [
        [0, 4, 0, 0, 0, 0],
        [4, 0, 8, 0, 0, 0],
        [0, 8, 0, 7, 0, 4],
        [0, 0, 7, 0, 9, 14],
        [0, 0, 0, 9, 0, 10],
        [0, 0, 4, 14, 10, 0],
    ]
    print("Dijkstra from 0:", dijkstra(6, graph, 0))

    INF = 10**9
    fw_graph = [
        [0, 5, INF, 10],
        [INF, 0, 3, INF],
        [INF, INF, 0, 1],
        [INF, INF, INF, 0],
    ]
    print("Floyd-Warshall All-Pairs:")
    for row in floyd_warshall(4, fw_graph):
        print(row)