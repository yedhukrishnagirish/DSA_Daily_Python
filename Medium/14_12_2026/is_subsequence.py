def is_subsequence(s, t):
    
    main_index = 0
    sub_index =0
    if len(s) == 0:
        return True
    
    while main_index<len(t) and sub_index < len(s):
        if(t[main_index] == s[sub_index]):
            sub_index = sub_index +1
        main_index += 1
    if(sub_index == len(s)):
        return True
    return False


if __name__ == "__main__":
    print(is_subsequence("abc", "ahbgdc"))  # True
    print(is_subsequence("axc", "ahbgdc"))  # False
    print(is_subsequence("ace", "abcde"))   # True
    print(is_subsequence("aec", "abcde"))   # False
    print(is_subsequence("aaa", "ababa"))   # True
    print(is_subsequence("aaa", "aba"))     # False
    print(is_subsequence("", "abc"))        # True
    print(is_subsequence("abc", ""))        # False
    print(is_subsequence("abc", "abc"))     # True
    print(is_subsequence("", ""))           # True
    print(is_subsequence("ab", "abcde"))    # True