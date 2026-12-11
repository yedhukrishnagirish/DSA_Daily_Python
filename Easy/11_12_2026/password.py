import re

def valid_password(password):
    pattern = r"(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[!@#$%^&*])[A-Za-z0-9!@#$%^&*]{8,16}"
    if re.fullmatch(pattern,password):
        return True
    return False

if __name__ == "__main__":
    print(valid_password("Hello@123"))

# The password must contain:
# - At least one uppercase letter.
# - At least one lowercase letter.
# - At least one digit.
# - At least one special character from !@#$%^&*.
# - A minimum of 8 and a maximum of 16 characters.
# - No spaces or characters outside the allowed set.