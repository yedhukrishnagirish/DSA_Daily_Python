def single_number(nums):
    i=0
    length = len(nums)
    nums.sort()
    print(nums)

    total=0

    while i<length:

        if i%2==0:
            total = total+nums[i]   
        else:
            total = nums[i] - total
            if( total !=0):
                return nums[i-1]
                     
        i+=1
    return nums[i-1]


if __name__ == "__main__":
    print(single_number([2, 2, 1]))           # Expected: 1
    print(single_number([4, 1, 2, 1, 2]))     # Expected: 4
    print(single_number([1]))                # Expected: 1
    print(single_number([7, 3, 5, 3, 7]))     # Expected: 5
    print(single_number([-1, -1, -2]))        # Expected: -2
    print(single_number([0, 1, 1]))          # Expected: 0
    print(single_number([9, 8, 7, 8, 9]))     # Expected: 7