def two_sum_efficient(array,target):
    seen = {}
    for i, num in enumerate(array):
        required = target - num
        if(required in seen):
            return [seen[required],i]
        seen[num] = i;

find_indices = two_sum_efficient([2,7,11,15],26)
print(f"my list is {find_indices}")