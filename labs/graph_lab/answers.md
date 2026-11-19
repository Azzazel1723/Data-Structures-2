# Graph Algorithms Lab: BFS, DFS, Dijkstra (answer sheet)

Program: `graph_lab.py` (run `python3 graph_lab.py`; its output matches the expected output line by line).

## Task 1: BFS

### A. Hand trace on Graph 1, start A

| Step | Node dequeued | Newly enqueued | Queue after the step (front ... back) |
|------|---------------|----------------|----------------------------------------|
| init | - | A | A |
| 1 | A | B, C | B, C |
| 2 | B | D, E | C, D, E |
| 3 | C | F | D, E, F |
| 4 | D | - | E, F |
| 5 | E | - (F already discovered) | F |
| 6 | F | G | G |
| 7 | G | - | (empty) |

Visit order: **A B C D E F G**

### C. Short answers

- **Why mark on enqueue?** That way each node enters the queue only once. If we marked on dequeue, a node could be enqueued again by another neighbour while it is still waiting. For example, F would be enqueued by both C and E. That wastes queue space (up to O(E) entries) and lets a later, longer path overwrite `parent`/`dist`.
- **Running time:** O(V + E). Each node is enqueued and dequeued once, and each adjacency list is scanned once (every undirected edge twice).
- **Why BFS fails on weighted graphs:** BFS minimises the *number of edges*, not the *sum of weights*. A path with more but cheaper edges can cost less. In Graph 2, A-B (1 edge) costs 4, but A-C-B (2 edges) costs 3.

## Task 2: DFS (iterative, mark on pop, push neighbours in reverse order)

### A. Hand trace on Graph 1, start A

| Step | Node popped | Action | Pushed (in this order) | Stack after (top first) |
|------|-------------|--------|------------------------|-------------------------|
| init | - | push start | A | A |
| 1 | A | visit A | C, B | B, C |
| 2 | B | visit B | E, D | D, E, C |
| 3 | D | visit D | - | E, C |
| 4 | E | visit E | F | F, C |
| 5 | F | visit F | G, C | C, G, C |
| 6 | C | visit C | - | G, C |
| 7 | G | visit G | - | C |
| 8 | C | already visited, skip | - | (empty) |

Visit order: **A B D E F C G**

### C. Short answers

- **Why can a node be in the stack twice?** A node is marked only when it is popped. Until then, a second neighbour can push it again. In the trace, C is pushed by A in step 1 and again by F in step 5. The copy pushed in step 5 is popped first and visited in step 6. The older copy from step 1 is skipped in **step 8**.
- **BFS vs DFS order:** BFS gives A B C D E F G (level by level: distance 0, 1, 2, 3). DFS gives A B D E F C G (it goes deep along A-B-D, backtracks to E-F-C, then G). The data structure explains the difference. The queue (FIFO) always continues with the *oldest* discovered node, which gives levels. The stack (LIFO) continues with the *newest* one, which goes deep first.

## Task 3: Dijkstra

### A. Hand trace on Graph 2, source A

| Step | Node settled (its dist) | Updates made (node = new dist via previous node) |
|------|-------------------------|--------------------------------------------------|
| init | - | A = 0, all others = INF |
| 1 | A (0) | B = 4 via A, C = 2 via A |
| 2 | C (2) | B = 3 via C, D = 10 via C, E = 12 via C |
| 3 | B (3) | D = 8 via B |
| 4 | D (8) | E = 10 via D, F = 14 via D |
| 5 | E (10) | F = 13 via E |
| 6 | F (13) | none |

| Node | A | B | C | D | E | F |
|------|---|---|---|---|---|---|
| Final dist | 0 | 3 | 2 | 8 | 10 | 13 |
| Final prev | - | C | A | B | D | E |

### C. Short answers

- **Relaxation (B: 4 → 3):** in step 2 we settle C with dist 2. Edge C-B has weight 1, so 2 + 1 = 3 < dist[B] = 4. The detour through C is cheaper, so dist[B] = 3 and prev[B] = C.
- **Negative weights:** Dijkstra treats a settled node as final. That holds because any other path would leave the settled set through a node with dist ≥ the current minimum, and adding non-negative edges can only make it longer. A negative edge breaks this: a path found later can lower the distance of a node that is already settled, but Dijkstra never revisits it. Example: A→B 2, A→C 3, C→B −2. Dijkstra settles B = 2, but the true distance is 1.
- **BFS and Dijkstra with all weights 1:** dist is then the number of edges. Nodes are discovered in non-decreasing distance, so the priority queue pops them in the same order as a plain FIFO queue. Dijkstra becomes BFS, and the queue replaces the heap (O(V + E) instead of O((V + E) log V)).
