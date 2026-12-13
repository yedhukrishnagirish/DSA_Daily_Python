def merge(nums1, m, nums2, n):
    i= m -1
    j = n-1
    pos= m+n -1

    while j>=0:
        if (i >=0 and nums1[i] > nums2[j]):
            nums1[pos] = nums1[i]
            pos -= 1
            i -=1
        else:
            nums1[pos] = nums2[j]
            pos -= 1
            j -=1
    return nums1



if __name__ == "__main__":
    print(merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
    # Expected: [1, 2, 2, 3, 5, 6]

    print(merge([1], 1, [], 0))
    # Expected: [1]

    print(merge([0], 0, [1], 1))
    # Expected: [1]

    print(merge([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3))
    # Expected: [1, 2, 3, 4, 5, 6]

    print(merge([-3, -1, 0, 0], 2, [-2, 2], 2))
    # Expected: [-3, -2, -1, 2]