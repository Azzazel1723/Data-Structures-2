import heapq
from collections import deque

INF = float("inf")

GRAPH = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F"], "D": ["B"],
         "E": ["B", "F"], "F": ["C", "E", "G"], "G": ["F"]}

WEDGES = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5), ("C", "D", 8),
          ("C", "E", 10), ("D", "E", 2), ("D", "F", 6), ("E", "F", 3)]
WGRAPH = {n: [] for n in "ABCDEF"}
for a, b, w in WEDGES:
    WGRAPH[a].append((b, w))
    WGRAPH[b].append((a, w))


def path_to(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


def bfs(graph, start):
    dist, parent = {start: 0}, {start: None}
    queue, order = deque([start]), []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            if v not in dist:
                dist[v], parent[v] = dist[u] + 1, u
                queue.append(v)
    return order, dist, parent


def shortest(graph, source, target):
    _, dist, parent = bfs(graph, source)
    if target not in dist:
        return f"Shortest {source} -> {target}: no path"
    return f"Shortest {source} -> {target}: distance {dist[target]}, path {' -> '.join(path_to(parent, target))}"


def dfs(graph, start):
    stack, visited, order = [start], set(), []
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        stack.extend(v for v in reversed(graph[u]) if v not in visited)
    return order


def dijkstra(graph, source):
    dist = {n: INF for n in graph}
    prev = {n: None for n in graph}
    dist[source] = 0

    def row(label):
        print(f"{label:<12} | " + " ".join(f"{n}={'INF' if d == INF else d}" for n, d in dist.items()))

    row("init")
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v], prev[v] = d + w, u
                heapq.heappush(pq, (dist[v], v))
        row(f"settle {u} ({d})")
    for n in graph:
        if n != source:
            print(f"{source} to {n}: " + (f"cost {dist[n]}: {' -> '.join(path_to(prev, n))}" if dist[n] < INF else "no path"))
    return dist, prev


if __name__ == "__main__":
    print("BFS order from A:", *bfs(GRAPH, "A")[0])
    print(shortest(GRAPH, "A", "G"))
    print(shortest(GRAPH, "D", "G"))
    print()
    print("DFS order from A:", *dfs(GRAPH, "A"))
    print("DFS order from G:", *dfs(GRAPH, "G"))
    print()
    dijkstra(WGRAPH, "A")

    assert shortest({"X": ["Y"], "Y": ["X"], "Z": []}, "X", "Z") == "Shortest X -> Z: no path"
    assert dfs(GRAPH, "D") == ["D", "B", "A", "C", "F", "E", "G"]
    assert bfs(GRAPH, "G")[0] == ["G", "F", "C", "E", "A", "B", "D"]
