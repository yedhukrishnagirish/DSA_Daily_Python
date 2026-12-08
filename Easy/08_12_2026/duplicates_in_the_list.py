def contains_duplicate_efficient(array):

    elements= set()
    for num in array:
        if(num in elements):
            return True
        elements.add(num)

    return False


is_not_unique = contains_duplicate_efficient([1,2,3,4,7])
print("is_not_unique " , is_not_unique)