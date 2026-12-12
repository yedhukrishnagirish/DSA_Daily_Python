def remove_duplicates(nums):
    unique_element = {}
    pos =0
    i = 0

    while i<len(nums):
        if(nums[i] not in unique_element):
            unique_element[nums[i]]=1
            temp = nums[i]
            nums[i] = nums[pos]
            nums[pos] = temp
            pos +=1
        i+=1

    print(nums[:pos])
    return pos


if __name__=="__main__":
    print(remove_duplicates([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))
    print(remove_duplicates([1, 1, 2]))
    print(remove_duplicates([2, 2, 2, 2]))