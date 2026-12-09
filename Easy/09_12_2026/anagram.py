def anagram(str1,str2):
    if(len(str1)!= len(str2)):
        return False
    str1_freq = {}
    for ele1 in str1:
        if ele1 in str1_freq:
            str1_freq[ele1] +=1
        else:
            str1_freq[ele1] = 1

    print("original Frequency ",str1_freq)

    for ele2 in str2:
            if ele2 in str1_freq:
                str1_freq[ele2] -=1
            else:
                str1_freq[ele2] = 1

    print("Reduced Frequency ",str1_freq)

    for ele in str1_freq:
        if str1_freq[ele]!=0:
            return False
    return True

if __name__=="__main__":
    print(anagram("cat","car"))