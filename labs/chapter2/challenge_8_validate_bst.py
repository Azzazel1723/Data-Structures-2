import math


class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root: Node | None, low=-math.inf, high=math.inf) -> bool:
    if root is None:
        return True
    return (low < root.val < high
            and is_valid_bst(root.left, low, root.val)
            and is_valid_bst(root.right, root.val, high))


if __name__ == "__main__":
    assert is_valid_bst(None)
    assert is_valid_bst(Node(1))
    assert not is_valid_bst(Node(5, Node(1), Node(8, Node(4), Node(9))))
    assert is_valid_bst(Node(5, Node(1), Node(8, Node(6), Node(9))))
    assert not is_valid_bst(Node(5, Node(3, None, Node(6)), Node(8)))
    assert not is_valid_bst(Node(5, Node(5)))
    assert not is_valid_bst(Node(5, None, Node(5)))
    print("all tests passed")
