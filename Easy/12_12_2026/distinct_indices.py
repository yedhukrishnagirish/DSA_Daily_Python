def contains_nearby_duplicate(nums, k):

    for i,num in enumerate(nums):
        j= i+1
        while(j<len(nums)):
            if(nums[i]==nums[j]):
                if(abs(i-j)<=k):
                    return True
            j +=1
    return False

if __name__=="__main__":
    print(contains_nearby_duplicate([1, 2, 3, 1], k = 3))
    print(contains_nearby_duplicate([1, 0, 1, 1], k = 1))
    print(contains_nearby_duplicate([1, 2, 3, 1, 2, 3], k = 2))
