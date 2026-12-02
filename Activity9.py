from collections import deque


class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for _ in range(V)]

    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)  # Remove this line for a directed graph

    def neighbors(self, u):
        return self.adj[u]

    def dfsFrom(self, start):
        visited = [False] * self.V
        print("Recursive DFS:", end=" ")
        self._dfsHelper(start, visited)
        print()

    def _dfsHelper(self, u, visited):
        visited[u] = True
        print(u, end=" ")
        for v in self.neighbors(u):
            if not visited[v]:
                self._dfsHelper(v, visited)

    def iterativeDFS(self, start):
        visited = [False] * self.V
        stack = [start]
        print("Iterative DFS:", end=" ")

        while stack:
            u = stack.pop()
            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()

    def bfs(self, start):
        visited = [False] * self.V
        distance = [-1] * self.V
        parent = [-1] * self.V
        queue = deque()

        visited[start] = True
        distance[start] = 0
        queue.append(start)

        print("BFS:", end=" ")

        while queue:
            u = queue.popleft()
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        print("Distance:", distance)
        print("Parent:", parent)


if __name__ == "__main__":
    g = Graph(6)

    # Sample undirected graph connections
    g.addEdge(0, 1)
    g.addEdge(0, 2)
    g.addEdge(1, 3)
    g.addEdge(1, 4)
    g.addEdge(2, 5)

    print("ADJACENCY LIST:")
    for i in range(g.V):
        print(i, ":", g.neighbors(i))

    print()
    g.dfsFrom(0)
    g.iterativeDFS(0)
    g.bfs(0)
