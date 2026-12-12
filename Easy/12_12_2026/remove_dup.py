def remove_element(nums, val):
    i =0 
    pos = 0
    is_locked = False

    while i<len(nums):
        if(nums[i]==val):
            if not is_locked:
                pos = i
            is_locked = True
        else:
            is_locked = False
            temp = nums[pos]
            nums[pos]=nums[i]
            nums[i] = temp
            pos +=1
            is_locked = True
        i+=1

    print(nums)
    return pos


if __name__ == "__main__":

    print(remove_element(nums = [3, 2, 2, 3], val = 3))
    print(remove_element(nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2))
    print(remove_element(nums = [1, 1, 1], val = 1))