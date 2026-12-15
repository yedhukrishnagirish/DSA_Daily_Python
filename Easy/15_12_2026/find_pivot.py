import math
def pivot_index(nums):

    if(len(nums)==0):
        return -1

    main_index = 0
    pivot_index = -math.inf
    is_pivot = False
    length = len(nums)
    left_sum = 0
    right_sum = 0
    current_index = 0

    while main_index<length:
        if (main_index - 1 ==-1):
            left_sum = 0
        else:
            left_sum += nums[main_index-1] 
     
        pivot_index = main_index
        current_index = main_index + 1
        right_sum = 0

        while current_index < length:
            right_sum += nums[current_index]
            current_index += 1
        main_index += 1

        if(left_sum == right_sum):
            is_pivot = True
            return pivot_index

    if(is_pivot):
        return pivot_index

    return -1

if __name__ == "__main__":

    # Normal cases
    print(pivot_index([1, 7, 3, 6, 5, 6]))  # 3
    print(pivot_index([1, 2, 3]))            # -1
    print(pivot_index([1, 2, 1]))            # 1

    # Pivot at beginning or end
    print(pivot_index([2, 1, -1]))           # 0
    print(pivot_index([-1, 1, 2]))           # 2

    # Single element
    print(pivot_index([5]))                  # 0
    print(pivot_index([-5]))                 # 0
    print(pivot_index([0]))                  # 0

    # Multiple possible pivots
    print(pivot_index([0, 0, 0]))            # 0
    print(pivot_index([-1, -1, 0, 1, 1, 0])) # 5

    # Negative numbers
    print(pivot_index([-1, -2, -3, -2, -1])) # 2

    # Two elements
    print(pivot_index([1, 0]))               # 0
    print(pivot_index([0, 1]))               # 1
    print(pivot_index([1, 1]))               # -1

    # Large inputs
    print(pivot_index([1] * 9999))           # 4999
    print(pivot_index([1] * 10000))          # -1
    print(pivot_index([0] * 10000))          # 0