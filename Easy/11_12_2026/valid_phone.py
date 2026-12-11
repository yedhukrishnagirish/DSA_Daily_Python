import re

def valid_phone_numbers(numbers):

    pattern1 = r"[0-9]{3}-[0-9]{3}-[0-9]{4}"
    pattern2 = r"\([0-9]{3}\)\s[0-9]{3}-[0-9]{4}"

    for num in numbers:
        if re.fullmatch(pattern1, num) or re.fullmatch(pattern2, num):
            print(num)


if __name__ == "__main__":
    numbers = [
        "987-123-4567",
        "123 456 7890",
        "(123) 456-7890",
        "123-456-789",
        "abc-123-4567",
        "123-456-7890",
        "(123)456-7890"
    ]

    valid_phone_numbers(numbers)