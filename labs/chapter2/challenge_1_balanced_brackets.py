PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(s: str) -> bool:
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIRS and (not stack or stack.pop() != PAIRS[ch]):
            return False
    return not stack


if __name__ == "__main__":
    assert is_balanced("(a[b]{c})")
    assert not is_balanced("([)]")
    assert not is_balanced("((")
    assert is_balanced("")
    assert not is_balanced(")")
    assert not is_balanced("(")
    assert is_balanced("no brackets at all")
    print("all tests passed")
