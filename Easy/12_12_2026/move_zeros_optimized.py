def move_zeroes(nums):
    nums_len = len(nums)-1
    i = 0
    pos = 0
    while(i<=nums_len):
        if(nums[i]!=0):
            temp = nums[i]
            nums[i] = nums[pos]
            nums[pos]=temp
            pos +=1
        i +=1

       
            
    return nums
            

if __name__=="__main__":
    print(move_zeroes([0, 0, 5, 2, 0, 4]))
    print(move_zeroes([0, 1, 0, 3, 12]))