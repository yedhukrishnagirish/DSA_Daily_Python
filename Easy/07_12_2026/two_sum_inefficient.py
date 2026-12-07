def find_sum_non_efficient(array,target):
    for i in range(len(array)):
        for j in range(i+1,len(array)):
            if(array[i]+array[j] == target):
                return [i,j]

    return [-1,-1]


sum_indices = find_sum_non_efficient([2,7,11,15],26)
print(sum_indices)

