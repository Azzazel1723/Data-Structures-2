class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def reverse_list(head: Node | None) -> Node | None:
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev, head = head, nxt
    return prev


def from_list(vals):
    head = None
    for v in reversed(vals):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    head = from_list([1, 2, 3])
    tail = head.next.next
    new_head = reverse_list(head)
    assert to_list(new_head) == [3, 2, 1]
    assert new_head is tail and head.next is None
    assert reverse_list(None) is None
    assert to_list(reverse_list(from_list([7]))) == [7]
    assert to_list(reverse_list(from_list([1, 2]))) == [2, 1]
    print("all tests passed")
