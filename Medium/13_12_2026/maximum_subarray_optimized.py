import math
def max_subarray(nums):
    max_sum = nums[0]
    current_sum = nums[0]
    current_window_sum = nums[0]
    i=1

    if len(nums) == 1:
        return nums[0]

    while i< len(nums):
        current_sum = current_sum+nums[i]
        if(current_sum <=nums[i]):
            current_sum = nums[i]
              
        if(current_sum >max_sum ):
            max_sum = current_sum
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