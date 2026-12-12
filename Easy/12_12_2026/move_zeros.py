def move_zeroes(nums):
    for i,num in enumerate(nums):
        next_index= i+1
        if (nums[i]==0):
            while (next_index<=len(nums)-1):
                if(nums[next_index]!=0):
                    temp = nums[i]
                    nums[i] = nums[next_index]
                    nums[next_index] = temp
                    break
                next_index +=1
        
    return nums
            

if __name__=="__main__":
    print(move_zeroes([0, 0, 5, 2, 0, 4]))
    print(move_zeroes([0, 1, 0, 3, 12]))