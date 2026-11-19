def lower_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(nums: list[int], target: int) -> tuple[int, int]:
    first = lower_bound(nums, target)
    if first == len(nums) or nums[first] != target:
        return -1, -1
    return first, lower_bound(nums, target + 1) - 1


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 8, 10], 8) == (3, 5)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 6) == (-1, -1)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 10) == (6, 6)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 5) == (0, 0)
    assert search_range([5, 7, 7, 8, 8, 8, 10], 11) == (-1, -1)
    assert search_range([], 1) == (-1, -1)
    assert search_range([2, 2, 2], 2) == (0, 2)
    print("all tests passed")
