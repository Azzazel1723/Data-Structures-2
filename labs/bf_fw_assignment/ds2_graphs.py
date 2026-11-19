import math
import random
import time

INF = math.inf


def bellman_ford(n, edges, src):
    dist = [INF] * n
    pred = [None] * n
    dist[src] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                pred[v] = u
                changed = True
        if not changed:
            return dist, pred, False
    return dist, pred, any(dist[u] + w < dist[v] for u, v, w in edges)


def bf_path(pred, src, target):
    path = [target]
    while path[-1] != src:
        if pred[path[-1]] is None:
            return None
        path.append(pred[path[-1]])
    return path[::-1]


def floyd_warshall(n, edges):
    dist = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    nxt = [[i if i == j else None for j in range(n)] for i in range(n)]
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v], nxt[u][v] = w, v
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di, ni = dist[i], nxt[i]
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
                    ni[j] = ni[k]
    return dist, nxt, any(dist[i][i] < 0 for i in range(n))


def fw_path(nxt, u, v):
    if nxt[u][v] is None:
        return None
    path = [u]
    while u != v:
        u = nxt[u][v]
        path.append(u)
    return path


def indexed(names, spec):
    ix = {c: i for i, c in enumerate(names)}
    return [(ix[a], ix[b], w) for a, b, w in spec]


def show(x):
    return "∞" if x == INF else str(x)


def route(names, path):
    return " -> ".join(names[x] for x in path) if path else "none"


if __name__ == "__main__":
    g1 = "SABCDE"
    e1 = indexed(g1, [("S", "A", 4), ("S", "B", 5), ("A", "C", 3), ("B", "A", -2),
                      ("B", "D", 6), ("C", "D", -1), ("C", "E", 5), ("D", "E", 2)])
    dist, pred, neg = bellman_ford(6, e1, 0)
    print("Graph 1: Bellman-Ford from S")
    for v in range(6):
        p = "-" if pred[v] is None else g1[pred[v]]
        print(f"  {g1[v]}: dist {show(dist[v]):>2}  pred {p}  path {route(g1, bf_path(pred, 0, v))}")
    print("  negative cycle:", neg)
    assert dist == [0, 3, 5, 6, 5, 7] and not neg
    assert bf_path(pred, 0, 5) == [0, 2, 1, 3, 4, 5]

    g2 = "WXYZ"
    e2 = indexed(g2, [("W", "X", 2), ("X", "Y", 3), ("Y", "Z", -6), ("Z", "X", 2)])
    dist, pred, neg = bellman_ford(4, e2, 0)
    print("\nGraph 2: Bellman-Ford from W")
    print("  after 3 passes:", "  ".join(f"{g2[v]}={show(dist[v])}" for v in range(4)))
    print("  negative cycle:", neg)
    assert dist == [0, -1, 3, -3] and neg

    g3 = "ABCD"
    s3 = [("A", "B", 5), ("A", "D", 10), ("B", "C", 3), ("C", "D", 1), ("D", "B", -2), ("C", "A", 8)]
    e3 = indexed(g3, s3)
    dist, nxt, neg = floyd_warshall(4, e3)
    print("\nGraph 3: Floyd-Warshall")
    print("      " + "".join(f"{c:>4}" for c in g3))
    for i in range(4):
        print(f"  {g3[i]}   " + "".join(f"{show(x):>4}" for x in dist[i]))
    for u, v in ((2, 1), (1, 0)):
        print(f"  {g3[u]} -> {g3[v]}: {show(dist[u][v])}  path {route(g3, fw_path(nxt, u, v))}")
    print("  negative cycle:", neg)
    assert dist == [[0, 5, 8, 9], [11, 0, 3, 4], [8, -1, 0, 1], [9, -2, 1, 0]] and not neg
    assert fw_path(nxt, 2, 1) == [2, 3, 1] and fw_path(nxt, 1, 0) == [1, 2, 0]
    assert all(bellman_ford(4, e3, s)[0] == dist[s] for s in range(4))

    dist, _, neg = floyd_warshall(4, indexed(g3, s3 + [("D", "A", -12)]))
    print("\nGraph 3 + D->A (-12): Floyd-Warshall")
    print("  diagonal:", "  ".join(f"{g3[i]}{g3[i]}={dist[i][i]}" for i in range(4)))
    print("  negative cycle:", neg)
    assert neg and all(dist[i][i] < 0 for i in range(4))

    e4 = [(0, 1, 2), (1, 2, -1)]
    dist, pred, neg = bellman_ford(4, e4, 0)
    fd, nxt, _ = floyd_warshall(4, e4)
    print("\nOwn test: 0->1 (2), 1->2 (-1), vertex 3 isolated")
    print("  Bellman-Ford from 0:", [show(x) for x in dist], " path to 3:", bf_path(pred, 0, 3))
    print("  Floyd-Warshall 2 -> 0:", show(fd[2][0]), " path:", fw_path(nxt, 2, 0))
    print("  Floyd-Warshall 0 -> 2:", show(fd[0][2]), " path:", fw_path(nxt, 0, 2))
    assert dist == [0, 2, 1, INF] and bf_path(pred, 0, 3) is None and not neg
    assert fd[2][0] == INF and fw_path(nxt, 2, 0) is None and fw_path(nxt, 0, 2) == [0, 1, 2]

    print("\nD-Timing: Floyd-Warshall on complete random graphs")
    print(f"  {'V':>4} {'edges':>7} {'seconds':>9} {'ratio':>6}")
    rng, prev = random.Random(1), None
    for n in (50, 100, 200):
        edges = [(u, v, rng.randint(1, 100)) for u in range(n) for v in range(n) if u != v]
        t = time.perf_counter()
        floyd_warshall(n, edges)
        t = time.perf_counter() - t
        print(f"  {n:>4} {len(edges):>7} {t:>9.4f} {'-' if prev is None else f'{t / prev:.1f}x':>6}")
        prev = t
    print("\nAll checks passed.")
