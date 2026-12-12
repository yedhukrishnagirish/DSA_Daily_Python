def single_number(nums):
    i=0
    length = len(nums)

    total=0

    while i<length:
        total = total ^ nums[i]
        i+=1
    return total

        


if __name__ == "__main__":
    print(single_number([2, 2, 1]))           # Expected: 1
    print(single_number([4, 1, 2, 1, 2]))     # Expected: 4
    print(single_number([1]))                # Expected: 1
    print(single_number([7, 3, 5, 3, 7]))     # Expected: 5
    print(single_number([-1, -1, -2]))        # Expected: -2
    print(single_number([0, 1, 1]))          # Expected: 0
    print(single_number([9, 8, 7, 8, 9]))     # Expected: 7