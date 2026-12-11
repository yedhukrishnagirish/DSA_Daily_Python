import re
def valid_palindrome(s):
    s = s.lower().replace(" ", "")
    s = re.sub(r"[\t:,./?$%^&*()_+=|\\[\]{}-]", "", s)
    print(s)

    s_len = len(s)-1
    index = 0

    while index<s_len:
        if(s[index]!=s[s_len]):
            return False
        index +=1
        s_len -=1

    return True


if __name__ == "__main__":
    print(valid_palindrome("A man, a plan,{} a canal:[] Panama[]"))