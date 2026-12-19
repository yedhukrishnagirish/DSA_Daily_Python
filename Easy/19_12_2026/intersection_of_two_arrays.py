def intersection(nums1, nums2):

    num1_unique = set()
    num2_unique = set()

    for num in nums1:
        num1_unique.add(num)

    for num in nums2:
            num2_unique.add(num)

    return list(num1_unique & num2_unique)


if __name__ == "__main__":

    # Normal cases
    print(intersection([1, 2, 2, 1], [2, 2]))
    # [2]

    print(intersection([4, 9, 5], [9, 4, 9, 8, 4]))
    # [4, 9]

    # No common elements
    print(intersection([1, 2, 3], [4, 5, 6]))
    # []

    # All elements common
    print(intersection([1, 2, 3], [3, 2, 1]))
    # [1, 2, 3]

    # Repeated elements
    print(intersection([5, 5, 5], [5, 5]))
    # [5]

    # Single elements
    print(intersection([1], [1]))  # [1]
    print(intersection([1], [2]))  # []

    # Zeroes
    print(intersection([0, 1, 0], [0, 2]))
    # [0]

    # Additional edge cases
    print(intersection([-1, -2, 3], [-2, -1]))
    # [-1, -2]

    print(intersection([], [1, 2]))  # []
    print(intersection([], []))      # []

    # Large input
    print(intersection([7] * 1000, [7] * 1000))
    # [7]