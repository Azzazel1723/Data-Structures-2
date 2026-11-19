import ctypes


class DynamicArray:
    def __init__(self):
        self.size = 0
        self.capacity = 1
        self.data = (ctypes.py_object * self.capacity)()

    def append(self, x) -> None:
        if self.size == self.capacity:
            self.capacity *= 2
            data = (ctypes.py_object * self.capacity)()
            for i in range(self.size):
                data[i] = self.data[i]
            self.data = data
        self.data[self.size] = x
        self.size += 1

    def _check(self, i):
        if not 0 <= i < self.size:
            raise IndexError("index out of range")

    def get(self, i):
        self._check(i)
        return self.data[i]

    def set(self, i, x) -> None:
        self._check(i)
        self.data[i] = x


def raises(fn):
    try:
        fn()
    except IndexError:
        return True
    return False


if __name__ == "__main__":
    a = DynamicArray()
    a.append("x")
    a.append("y")
    assert (a.size, a.capacity) == (2, 2)
    a.append("z")
    assert (a.size, a.capacity) == (3, 4)
    assert [a.get(i) for i in range(3)] == ["x", "y", "z"]
    for i in range(10):
        a.append(i)
    assert (a.size, a.capacity) == (13, 16)
    a.set(0, "first")
    assert a.get(0) == "first" and a.get(12) == 9
    assert raises(lambda: a.get(13)) and raises(lambda: a.get(-1))
    assert raises(lambda: a.set(13, 0)) and raises(lambda: DynamicArray().get(0))
    print("all tests passed")
