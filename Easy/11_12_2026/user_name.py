import re

def valid_username(username):
    pattern = r"[a-zA-Z][a-zA-Z0-9_]{4,10}"
    if(re.fullmatch(pattern,username)):
        return True

    return False

if __name__ == "__main__":
    print(valid_username("Josdsds_12"))


#Difficulty: Easy

# Write a Python function to validate a username using regex.
# Rules
# - Must start with an English letter (uppercase or lowercase).
# - Can contain letters, numbers and underscores (_).
# - Must contain a minimum of 5 and a maximum of 10 characters in total.
# - No spaces or other special characters are allowed.