def reverse_string(s):
    index = 0;
    last_index = len(s)-1

    while index != (len(s) //2):
        temp = s[index]
        s[index] = s[last_index]
        s[last_index] = temp
        index +=1
        last_index -=1

    return s

if __name__ == "__main__":
    print(reverse_string(["h","e","l","l","o"]))  # ['o','l','l','e','h']
    print(reverse_string(["a","b","c","d"]))     # ['d','c','b','a']
    print(reverse_string(["a"]))                 # ['a']
    print(reverse_string(["a","b"]))             # ['b','a']
    print(reverse_string(["a","a","a"]))         # ['a','a','a']
    print(reverse_string(["a","b","a"]))         # ['a','b','a']
    print(reverse_string(["A","b","C"]))          # ['C','b','A']
    print(reverse_string(["1","@"," "]))         # [' ','@','1']
    print(reverse_string([]))                    # []