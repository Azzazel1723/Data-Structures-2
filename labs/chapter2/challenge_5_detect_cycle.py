class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def has_cycle(head: Node | None) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def build(n, loop_to=None):
    nodes = [Node(i) for i in range(1, n + 1)]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    assert has_cycle(build(5, loop_to=1))
    assert not has_cycle(build(5))
    assert not has_cycle(None)
    assert not has_cycle(build(1))
    assert has_cycle(build(1, loop_to=0))
    assert has_cycle(build(2, loop_to=0))
    print("all tests passed")
