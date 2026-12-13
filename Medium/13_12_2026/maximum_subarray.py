import math
def max_subarray(nums):
    max_sum = -math.inf
    current_sum = -math.inf
    current_window_sum = -math.inf
    i=0

    if len(nums) == 1:
        return nums[0]

    while i< len(nums):
        current_sum = nums[i]
        current_window_sum = current_sum
        j = i+1
        while j<len(nums):
            current_sum = current_sum+nums[j]
            if(current_window_sum <=current_sum ):
                current_window_sum = current_sum
              
            j +=1
        if(current_window_sum >max_sum ):
            max_sum = current_window_sum
        i +=1
    return max_sum

    
if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(max_subarray([1]))                  # 1
    print(max_subarray([5, 4, -1, 7, 8]))     # 23
    print(max_subarray([-3, -2, -5]))         # -2
    print(max_subarray([1, 2, 3, 4]))         # 10
    print(max_subarray([4, -10, 5, 6]))       # 11
    print(max_subarray([0, 0, 0]))            # 0
    print(max_subarray([-5]))                 # -5
    print(max_subarray([2, -1, 2, 3, -9]))    # 6