def search(nums, target):
    return recursive_search(nums,target,0,len(nums))

def recursive_search(nums, target,left, right):

    middle = (left+right)//2
    if(left>=right):
        return -1
    if(nums[middle] == target):
        return middle


    if(target<nums[middle]):
        return recursive_search(nums, target,left, middle)
    else:
        return recursive_search(nums, target,middle+1, right)



if __name__ == "__main__":
    print(search([-1, 0, 3, 5, 9, 12], 9))  # Expected: 4
    print(search([-1, 0, 3, 5, 9, 12], 2))  # Expected: -1
    print(search([1, 3, 5, 7, 9], 1))      # Expected: 0
    print(search([1, 3, 5, 7, 9], 9))      # Expected: 4
    print(search([1, 3, 5, 7, 9], 6))      # Expected: -1
    print(search([5], 5))                  # Expected: 0
    print(search([5], 2))                  # Expected: -1
    print(search([2, 4], 4))               # Expected: 1