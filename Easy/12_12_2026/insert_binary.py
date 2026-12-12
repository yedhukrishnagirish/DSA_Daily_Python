def search_insert(nums, target):
    left = 0
    right = len(nums)

    while left < right:
        middle = (left + right) // 2

        if target <= nums[middle]:
            right = middle
        else:

            left = middle + 1

    return right

if __name__ == "__main__":
    print(search_insert([1, 3, 5, 6], 5))  # Expected: 2
    print(search_insert([1, 3, 5, 6], 2))  # Expected: 1
    print(search_insert([1, 3, 5, 6], 7))  # Expected: 4
    print(search_insert([1, 3, 5, 6], 0))  # Expected: 0
    print(search_insert([1, 3, 5, 6], 4))  # Expected: 2
    print(search_insert([1], 0))          # Expected: 0
    print(search_insert([1], 1))          # Expected: 0
    print(search_insert([1], 2))          # Expected: 1
    print(search_insert([-5, -2, 0, 3], -3))  # Expected: 1