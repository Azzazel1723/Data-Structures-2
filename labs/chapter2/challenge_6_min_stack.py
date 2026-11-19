class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, x) -> None:
        self.items.append(x)
        self.mins.append(min(x, self.mins[-1]) if self.mins else x)

    def pop(self) -> None:
        if not self.items:
            raise IndexError("pop from empty stack")
        self.items.pop()
        self.mins.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return self.mins[-1]


if __name__ == "__main__":
    s = MinStack()
    for x in (3, 5, 2):
        s.push(x)
    assert s.get_min() == 2 and s.top() == 2
    s.pop()
    assert s.get_min() == 3 and s.top() == 5
    s.push(3)
    s.push(1)
    s.pop()
    assert s.get_min() == 3
    s.pop()
    s.pop()
    s.pop()
    try:
        s.pop()
        raise AssertionError("pop on empty stack must raise")
    except IndexError:
        pass
    print("all tests passed")
