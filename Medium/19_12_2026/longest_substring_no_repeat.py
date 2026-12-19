def length_of_longest_substring(s):

    longest_string = ""
    unique_char = set()
    maximum_len = 0
    lcs = ""
    current_string_len = 0

    for letter in s:

        if letter in unique_char:
            if current_string_len>maximum_len:
                maximum_len = len(longest_string)
                lcs = ""
                lcs+=longest_string
            longest_string += letter
            trim_index = longest_string.index(letter)
            longest_string = longest_string[trim_index+1:]
            unique_char = set(longest_string)

            current_string_len = len(longest_string)
        else:
            unique_char.add(letter)
            longest_string+=letter
            current_string_len = len(longest_string)

    if current_string_len > maximum_len:
        return current_string_len
    else:
        return maximum_len
    


if __name__ == "__main__":

    # Normal cases
    print(length_of_longest_substring("abcabcbb"))  # 3
    print(length_of_longest_substring("pwwkew"))     # 3
    print(length_of_longest_substring("dvdf"))       # 3

    # # All identical characters
    print(length_of_longest_substring("bbbbb"))     # 1

    # All unique characters
    print(length_of_longest_substring("abcdef"))    # 6

    # Empty and single characters
    print(length_of_longest_substring(""))          # 0
    print(length_of_longest_substring("a"))         # 1
    print(length_of_longest_substring("aa"))        # 1
    print(length_of_longest_substring("ab"))        # 2

    # Tricky repeated characters
    print(length_of_longest_substring("abba"))      # 2
    print(length_of_longest_substring("tmmzuxt"))   # 5
    print(length_of_longest_substring("aab"))       # 2
    print(length_of_longest_substring("abcadef"))   # 6
    print(length_of_longest_substring("abccdef"))   # 4
    print(length_of_longest_substring("abcdaef"))   # 6

    # Case sensitivity
    print(length_of_longest_substring("aAbB"))      # 4

    # Spaces, digits and symbols
    print(length_of_longest_substring(" "))         # 1
    print(length_of_longest_substring("a b c"))     # 3
    print(length_of_longest_substring("123123"))    # 3
    print(length_of_longest_substring("a@1#a"))      # 4

    # Large inputs
    print(length_of_longest_substring("a" * 50000))       # 1
    print(length_of_longest_substring("abcd" * 10000))   # 4