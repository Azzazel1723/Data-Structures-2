class QueueFromStacks:
    def __init__(self):
        self.in_ = []
        self.out = []

    def enqueue(self, x) -> None:
        self.in_.append(x)

    def dequeue(self):
        if not self.out:
            while self.in_:
                self.out.append(self.in_.pop())
        if not self.out:
            raise IndexError("dequeue from empty queue")
        return self.out.pop()


if __name__ == "__main__":
    q = QueueFromStacks()
    for x in (1, 2, 3):
        q.enqueue(x)
    assert q.dequeue() == 1
    q.enqueue(4)
    assert [q.dequeue() for _ in range(3)] == [2, 3, 4]
    try:
        q.dequeue()
        raise AssertionError("empty dequeue must raise")
    except IndexError:
        pass
    q.enqueue("a")
    assert q.dequeue() == "a"
    print("all tests passed")
