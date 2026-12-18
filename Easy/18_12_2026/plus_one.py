def plus_one(digits):
    # Your code here
    digit_sum = 0
    digit_carry = 1

    index = len(digits)-1

    while index>=0:
        digit_sum = digits[index] + digit_carry
        if(digit_sum>=10):
            digit_carry = 1
        else:
            digit_carry = 0

        digits[index] = digit_sum %10
        index -=1

    if digit_carry ==1:
        digits.insert(0, 1)

    return digits



    


if __name__ == "__main__":

    # Normal cases
    print(plus_one([1, 2, 3]))       # [1, 2, 4]
    print(plus_one([4, 3, 2, 1]))    # [4, 3, 2, 2]

    # Single digit
    print(plus_one([0]))             # [1]
    print(plus_one([5]))             # [6]
    print(plus_one([9]))             # [1, 0]

    # Carry propagation
    print(plus_one([1, 2, 9]))       # [1, 3, 0]
    print(plus_one([1, 9, 9]))       # [2, 0, 0]
    print(plus_one([1, 9, 9, 9]))    # [2, 0, 0, 0]

    # All digits are nine
    print(plus_one([9, 9]))          # [1, 0, 0]
    print(plus_one([9, 9, 9]))       # [1, 0, 0, 0]

    # Zeroes and mixed digits
    print(plus_one([1, 0, 0]))       # [1, 0, 1]
    print(plus_one([9, 0, 9]))       # [9, 1, 0]
    print(plus_one([9, 9, 0]))       # [9, 9, 1]
    print(plus_one([1, 0, 9, 9]))    # [1, 1, 0, 0]

    # Large input
    print(plus_one([9] * 100))       # [1] + 100 zeroes