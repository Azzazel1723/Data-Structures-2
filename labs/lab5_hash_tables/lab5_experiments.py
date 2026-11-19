import time
from bisect import bisect_left
from itertools import product

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from lab5g_starter import *

URLS = [f"site{i}.com" for i in range(1, 201)]
COLOURS = ["red", "blue", "green", "black", "white", "grey", "pink", "gold", "navy", "olive"]
MATERIALS = ["cotton", "steel", "wooden", "leather", "glass", "plastic", "wool", "silk", "bamboo", "copper"]
ITEMS = ["shirt", "kettle", "chair", "wallet", "vase", "bottle", "scarf", "pillow", "lamp", "mug"]
SIZES = ["XS", "S", "M", "L", "XL"]
NAMES = [" ".join(p) for p in product(COLOURS, MATERIALS, ITEMS, SIZES)]


def timed(f, *args):
    t = time.perf_counter()
    result = f(*args)
    return result, time.perf_counter() - t


def fill(size, keys, fn=hash_python, resize=False):
    t = HashTable(size, hash_fn=fn, resize=resize)
    for k in keys:
        t.put(k, k)
    return t


def steps_per_lookup(t, keys):
    t.steps = 0
    for k in keys:
        t.get(k)
    return t.steps / len(keys)


def chain(t, i):
    out, node = [], t.slots[i]
    while node:
        out.append(node.key)
        node = node.next
    return out


def part_a1():
    phone_book = {"jenny": "8675309", "emergency": "911"}
    dns = {"google.com": "74.125.239.133", "facebook.com": "173.252.120.6", "scribd.com": "23.235.47.175"}
    print("A1 lookup:", phone_book["jenny"], dns["scribd.com"])
    print("A1 missing:", phone_book.get("bob"), dns.get("example.com", "unknown"))
    phone_book["jenny"] = "5551234"
    print("A1 update:", phone_book["jenny"])


def vote_list(arrivals):
    voted, repeats = [], 0
    for v in arrivals:
        if v in voted:
            repeats += 1
        else:
            voted.append(v)
    return repeats


def vote_dict(arrivals):
    voted, repeats = {}, 0
    for v in arrivals:
        if voted.get(v):
            repeats += 1
        else:
            voted[v] = True
    return repeats


def vote_set(arrivals):
    return len(arrivals) - len(set(arrivals))


def part_a2(rng):
    arrivals = [rng.randrange(15000) for _ in range(20000)]
    for f in (vote_list, vote_dict, vote_set):
        repeats, secs = timed(f, arrivals)
        print(f"A2 {f.__name__}: {repeats} repeats in {secs:.4f} s")


def requests(rng):
    return rng.choices(URLS, weights=[1 / i for i in range(1, 201)], k=5000)


def part_a3(reqs):
    calls, cache = 0, {}

    def server(url):
        nonlocal calls
        calls += 1
        return f"<html>{url}</html>"

    def get_page(url):
        if url not in cache:
            cache[url] = server(url)
        return cache[url]

    for url in reqs:
        get_page(url)
    print(f"A3 no cache: {len(reqs)} calls, hit rate 0%, server time {len(reqs) * 0.05:.1f} s")
    print(f"A3 cache: {calls} calls, hit rate {1 - calls / len(reqs):.1%}, server time {calls * 0.05:.1f} s")


def part_b2(rng):
    table = [None] * 10

    def next_empty_slot(x):
        i = table.index(None)
        table[i] = x
        return i

    for name, f in {"5.1 f(x) = 1": lambda x: 1, "5.2 f(x) = rand()": lambda x: rng.random(),
                    "5.3 f(x) = next_empty_slot()": next_empty_slot, "5.4 f(x) = len(x)": len}.items():
        print(f"B2 {name}: {'consistent' if f('apple') == f('apple') else 'NOT consistent'}")


def part_b3():
    for keys in (["Esther", "Ben", "Bob", "Dan"], ["A", "AA", "AAA", "AAAA"], ["Maus", "Fun Home", "Watchmen"]):
        for name, f in BOOK_FUNCTIONS.items():
            slots = [f(k, 10) for k in keys]
            print(f"B3 {keys} {name}: slots {slots}, collisions {len(keys) - len(set(slots))}")


def part_b4():
    used = {}
    for name, f in {**BOOK_FUNCTIONS, **GOOD_FUNCTIONS}.items():
        t = fill(1000, NAMES, f)
        lengths = t.chain_lengths()
        used[name] = sum(1 for n in lengths if n)
        print(f"B4 {name}: slots used {used[name]}, longest {max(lengths)}, "
              f"steps/lookup {steps_per_lookup(t, NAMES):.2f}")
    plt.figure(figsize=(9, 4))
    plt.bar(list(used), list(used.values()))
    plt.xticks(rotation=20)
    plt.ylabel("slots used (of 1,000)")
    plt.title("B4: 5,000 names in 1,000 slots")
    plt.tight_layout()
    plt.savefig("b4_slots_used.png")


def part_c4():
    words = ["apple", "banana", "avocado", "cherry", "apricot", "blueberry", "date", "artichoke"]
    t = fill(26, words, hash_c)
    for i, letter in enumerate("abcdef"):
        print(f"C4 {letter}: {' -> '.join(chain(t, i))}")
    print(f"C4 steps to find apple: {steps_per_lookup(t, ['apple']):.0f}")


def part_d1(rng):
    alphas = [0.25, 0.5, 0.7, 0.9, 1, 1.5, 2, 3]
    hit, miss = [], []
    for a in alphas:
        n = int(a * 4096)
        keys = rng.sample(range(10 ** 12), 2 * n)
        t = fill(4096, keys[:n])
        hit.append(steps_per_lookup(t, keys[:n]))
        miss.append(steps_per_lookup(t, keys[n:]))
        print(f"D1 alpha {a}: present {hit[-1]:.3f}, absent {miss[-1]:.3f}, longest {max(t.chain_lengths())}")
    plt.figure()
    plt.plot(alphas, hit, "o-", label="present (measured)")
    plt.plot(alphas, miss, "s-", label="absent (measured)")
    plt.plot(alphas, [1 + a / 2 for a in alphas], "--", label="1 + alpha/2")
    plt.plot(alphas, alphas, ":", label="alpha")
    plt.axvline(0.7, color="grey", linewidth=1, label="0.7")
    plt.xlabel("load factor alpha")
    plt.ylabel("nodes visited per lookup")
    plt.title("D1: chaining, 4,096 slots")
    plt.legend()
    plt.savefig("d1_load_factor.png")


def part_d2(rng):
    keys = rng.sample(range(10 ** 12), 100000)
    for limit in (0.5, 0.7, 1, 2, 4):
        t = HashTable(8, max_load=limit)
        for k in keys:
            t.put(k, k)
        print(f"D2 limit {limit}: size {t.size}, load {t.load_factor():.3f}, moves {t.moves}, "
              f"steps/lookup {steps_per_lookup(t, keys):.3f}")


def part_e1(rng):
    ns = [1000, 10000, 100000, 1000000]
    times = {"simple search": [], "binary search": [], "dict lookup": []}
    for n in ns:
        keys = list(range(n))
        table = dict.fromkeys(keys)
        targets = [rng.randrange(n) for _ in range(100000)]
        for name, f, q in (("simple search", lambda x: x in keys, 100),
                           ("binary search", lambda x: keys[bisect_left(keys, x)] == x, len(targets)),
                           ("dict lookup", lambda x: x in table, len(targets))):
            times[name].append(timed(lambda: [f(x) for x in targets[:q]])[1] / q)
        print(f"E1 n={n}: " + ", ".join(f"{k} {v[-1] * 1e9:.0f} ns" for k, v in times.items()))
    plt.figure()
    for name, ys in times.items():
        plt.loglog(ns, ys, "o-", label=name)
    plt.xlabel("n")
    plt.ylabel("seconds per lookup")
    plt.title("E1: O(n) vs O(log n) vs O(1)")
    plt.legend()
    plt.savefig("e1_search_loglog.png")


def part_e2():
    names = [f"aaron{i}" for i in range(300)]
    for name, f in (("hash_c", hash_c), ("Python hash", hash_python)):
        t = fill(26, names, f)
        lengths = t.chain_lengths()
        print(f"E2 {name}: slots used {sum(1 for n in lengths if n)}, longest {max(lengths)}, "
              f"steps/lookup {steps_per_lookup(t, names):.2f}")


def challenge_lru(reqs):
    caps = [5, 10, 20, 50, 100, 200]
    rates = []
    for cap in caps:
        c = LRUCache(cap)
        for url in reqs:
            c.get(url, str.upper)
        rates.append(c.hits / len(reqs))
        print(f"LRU capacity {cap}: hit rate {rates[-1]:.1%}, evictions {c.evictions}")
    plt.figure()
    plt.semilogx(caps, rates, "o-")
    plt.xlabel("capacity")
    plt.ylabel("hit rate")
    plt.title("LRU cache on the A3 workload")
    plt.savefig("lru_hit_rate.png")


if __name__ == "__main__":
    rng = random.Random(5)
    reqs = requests(rng)
    part_a1()
    part_a2(rng)
    part_a3(reqs)
    part_b2(rng)
    part_b3()
    part_b4()
    part_c4()
    part_d1(rng)
    part_d2(rng)
    part_e1(rng)
    part_e2()
    challenge_lru(reqs)
