def missing_number(nums):
    length = len(nums)
    total = 0
    for num in nums:
        total = total + num
    diff = (length * (length+1))//2
    return abs(diff - total)


if __name__ == "__main__":
    print(missing_number([3, 0, 1]))  # Expected: 2
    print(missing_number([0, 1]))     # Expected: 2
    print(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # Expected: 8
    print(missing_number([1]))        # Expected: 0
    print(missing_number([0]))        # Expected: 1
    print(missing_number([4, 2, 0, 1]))  # Expected: 3
    print(missing_number([4, 3, 2, 1]))  # Expected: 0
    print(missing_number([0, 1, 2, 3]))  # Expected: 4