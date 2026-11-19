# Lab 5: Hash Tables, Results Sheet

Name: ____________________  Student ID: ____________  Date: ____________

Run `python lab5g_starter.py` (5 × PASS) and `python lab5_experiments.py` (prints every number below and saves `b4_slots_used.png`, `d1_load_factor.png`, `e1_search_loglog.png`, `lru_hit_rate.png`). Seed `random.Random(5)`. Timings depend on the machine. The Python `hash()` rows change a little between runs because Python randomizes string hashes (`PYTHONHASHSEED`).

## Table 1. Part A2-A3

| Measurement | List | Dict / cache |
|---|---|---|
| Voting: time for 20,000 arrivals | 0.341 s | 0.0008 s (set: 0.0003 s) |
| Voting: repeat visits found | 9,013 | 9,013 |
| Cache: server calls for 5,000 requests | 5,000 (no cache) | 199 |
| Cache: hit rate | 0% | 96.0% |
| Cache: server time at 50 ms per call | 250.0 s | 10.0 s |

Only 199 of the 200 URLs were requested at least once, so the cache calls the server 199 times. Every later request is a hit.

## Table 2. Part B3: slots in a 10-slot table (collisions in brackets)

| Keys | A | B | C | D | Good functions (ours) | Book's answer |
|---|---|---|---|---|---|---|
| Esther, Ben, Bob, Dan | 1,1,1,1 (3) | 6,3,3,3 (2) | 4,1,1,3 (1) | 0,7,3,2 (0) | D | C, D |
| A, AA, AAA, AAAA | 1,1,1,1 (3) | 1,2,3,4 (0) | 0,0,0,0 (3) | 2,4,6,8 (0) | B, D | B, D |
| Maus, Fun Home, Watchmen | 1,1,1 (2) | 4,8,8 (1) | 2,5,2 (1) | 3,7,5 (0) | D | B, C, D |

Assumptions:
- Every function is taken mod 10.
- B counts every character, including the space ("Fun Home" = 8).
- C uses the first letter, ignoring case (a = 0).
- D sums letters only and ignores case and spaces.
- Collisions = keys − distinct slots.

Disagreements with the book's key:
- 5.5, function C: Ben and Bob both start with b, so they share slot 1. The book only notes that the first letters are mostly different.
- 5.7, function B: with the space counted, "Fun Home" and "Watchmen" both have length 8. Without the space it is 7, B has no collisions and our result matches the book.
- 5.7, function C: M = 12 and W = 22 are both 2 mod 10. The book compares the letters before applying the mod.

So the book's verdicts are right about the letters, but in a real 10-slot table only D has no collisions on all three data sets.

## Table 3. Part B4: 5,000 names, 1,000 slots

| Function | Slots used | Longest list | Steps per lookup |
|---|---|---|---|
| A: always 1 | 1 | 5,000 | 2,500.50 |
| B: length | 10 | 1,118 | 423.00 |
| C: first letter | 7 | 1,500 | 450.50 |
| D: prime-letter sum | 503 | 31 | 7.95 |
| polynomial | 995 | 12 | 3.47 |
| Python hash() | 993 | 13 | 3.50 |
| SHA-256 | 994 | 12 | 3.50 |

The names look like "red cotton shirt M" (10 colours × 10 materials × 10 items × 5 sizes). B only sees 10 distinct lengths and C only 7 distinct first letters. D's sums all fall between 368 and 941, so at most 574 slots can be reached, and anagrams collide. The three good functions get close to the ideal of 1 + α/2 = 3.5.

## Table 4. Part D2: resize thresholds (100,000 keys, start size 8)

| Resize when load factor > | Final slots | Final load factor | Total moves | Steps per lookup |
|---|---|---|---|---|
| 0.5 | 262,144 | 0.381 | 131,083 | 1.191 |
| 0.7 | 262,144 | 0.381 | 183,503 | 1.191 |
| 1 | 131,072 | 0.763 | 131,078 | 1.383 |
| 2 | 65,536 | 1.526 | 131,069 | 1.767 |
| 4 | 32,768 | 3.052 | 131,052 | 2.528 |

## Short answers

**A1.** An array is indexed by position, not by name. Finding "jenny" would mean scanning it in O(n), or keeping it sorted at O(n) per insert. A dict maps the key straight to its slot in O(1).

**B2.**
- 5.1 (f = 1) is consistent but bad: every key goes to one slot, so the table becomes one linked list.
- 5.2 (rand) is not consistent: a key gets a new slot on every call, so you can never find it again.
- 5.3 (next empty slot) is not consistent: the answer depends on the table's state, not on the key.
- 5.4 (len) is consistent but bad: keys of the same length always collide, and only as many slots as there are distinct lengths are used.

**C4.** Slots a: artichoke → apricot → avocado → apple. b: blueberry → banana. c: cherry. d: date. e and f are empty. Finding apple takes 4 steps. All four a-words hash to slot 0, and `put` adds new nodes at the front, so the list is in reverse insertion order. apple was inserted first, so it is at the tail. The load factor is only 8/26 ≈ 0.31, but a skewed hash function still produces a long chain.

**D3.**
- (a) Cost grows linearly with α: about 1 + α/2 nodes for a present key and α nodes for an absent key. The measured points sit on both theory lines within about 0.03 (plot). Cost per operation is O(1 + α), with no sudden jump.
- (b) Resizing earlier gives shorter chains (1.19 steps at limit 0.5 against 2.53 at limit 4). The cost is memory: 2.6 slots per item against 0.33. Total moves stay below 2n for every limit. They depend on the count at the last resize, which is why 0.7 moves more than 0.5 here.
- (c) The table doubles, so the resizes move n + n/2 + n/4 + … < 2n items in total. Spread over n inserts, that is O(1) each (amortised). In D2, 100,000 inserts never needed more than 183,503 moves.
- (d) For chaining, 0.7 is a sensible, slightly conservative choice. At 0.7 a lookup costs about 1.35 steps for a present key and 0.7 for an absent one, and chaining still works well at α = 1 (Java uses 0.75). For open addressing the cost grows like 1/(1 − α). An unsuccessful linear-probing search costs ½(1 + 1/(1 − α)²): about 6 probes at 0.7 and 50 at 0.9. So 0.7 is roughly the upper limit there, and 0.5-0.7 is the usual range (Python's dict uses 2/3).

**E1.** Time per lookup:

| n | simple search | binary search | dict |
|---|---|---|---|
| 1,000 | 1,861 ns | 118 ns | 39 ns |
| 10,000 | 14,953 ns | 158 ns | 44 ns |
| 100,000 | 183,300 ns | 227 ns | 65 ns |
| 1,000,000 | 1,633,284 ns | 520 ns | 290 ns |

- Simple search grows about 10× per decade, a slope of 1 on log-log axes (O(n)).
- Binary search grows slowly (O(log n)).
- The dict line is the flat one: the number of operations per lookup does not depend on n.

The dict line still rises because at large n the table and its int objects no longer fit in the CPU caches. Each lookup then waits on main memory, which is a hardware cost, not an algorithmic one. Binary search rises for the same reason.

**E2.**
- hash_c: 1 slot used, longest list 300, 150.5 steps per lookup = (n + 1)/2. This is the chapter's worst case: O(n), no better than simple search.
- Python hash: 26 slots used, longest list 20, 6.64 steps. This matches 1 + α/2 = 6.77 at α = 300/26, the average case (O(1) for a fixed load factor, and about 1.2 steps if the table were allowed to resize to 832 slots).

The chapter's table says hash tables are O(1) on average and O(n) in the worst case. The worst case is exactly what happens when the hash function sends every key to one slot.

## Mini challenge: LRU cache

| Capacity | 5 | 10 | 20 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|
| Hit rate | 20.6% | 31.9% | 46.5% | 66.6% | 82.7% | 96.0% |

Plot: `lru_hit_rate.png` (log x-axis).

- **Why dict + doubly linked list.** A dict alone finds a key in O(1) but keeps no recency order, so finding the least recently used key means scanning everything (O(n)). A list alone keeps the order, but finding a key and moving it out of the middle is O(n). The doubly linked list can unlink a node and push it to the front in O(1) given a pointer to it, and the dict supplies that pointer in O(1).
- **Curve shape.** Requests follow weights 1/i (Zipf), so the top k pages carry about H_k / H_200 ≈ ln k / ln 200 of the traffic. That is why the hit rate is roughly a straight line on a log x-axis: a few very popular pages give most of the hits, and each doubling of capacity adds a similar amount. LRU stays below the ideal top-k share (39% at k = 5, 50% at k = 10) because rarely requested pages briefly push popular ones out. At capacity 200 everything fits, and only the 199 first-time misses remain (96%).
