def remove_duplicates(nums):
    if len(nums) == 0:
        return 0

    pos = 1
    i = 1

    while i < len(nums):
        if nums[i] != nums[pos - 1]:
            nums[pos] = nums[i]
            pos += 1

        i += 1
    print(nums)
    return pos


if __name__ == "__main__":
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

    k = remove_duplicates(nums)

    print(nums[:k])
    print(k)