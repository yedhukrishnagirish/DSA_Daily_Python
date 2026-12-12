def contains_nearby_duplicate(nums, k):
    unique_dict = {}
    for i,num in enumerate(nums):
        if num in unique_dict:
            if(abs(unique_dict[num] - i)<=k):
                return True
        unique_dict[num]=i
    return False
    

if __name__=="__main__":
    print(contains_nearby_duplicate([1, 2, 3, 1], k = 3))
    print(contains_nearby_duplicate([1, 0, 1, 1], k = 1))
    print(contains_nearby_duplicate([1, 2, 3, 1, 2, 3], k = 2))
