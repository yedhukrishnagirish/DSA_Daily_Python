def majority_element(array):
    expected_count = len(array)/2
    freq_ele = {}
    for num in array:
        if num in freq_ele:
            freq_ele[num] +=1
        else:
            freq_ele[num] = 1

    for ele in freq_ele:
        if freq_ele[ele] > expected_count:
            return ele
    return None

if __name__=="__main__":

    print(majority_element([2, 1, 1, 1, 1, 2, 2]))