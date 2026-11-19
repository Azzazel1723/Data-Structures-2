def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    raise ValueError("no pair adds up to target")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([-3, 4, 3, 90], 0) == (0, 2)
    assert two_sum([0, 4, 3, 0], 0) == (0, 3)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([-1, -2, -3, -4, -5], -8) == (2, 4)
    print("all tests passed")
