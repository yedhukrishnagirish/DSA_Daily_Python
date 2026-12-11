import re

def valid_date(date):
    # pattern = r"(0[1-9]|[1-2][0-9]|3[0-1])\-(0[1-9]|1[0-2])\-[0-9]{4}"
    pattern = r"(?!00)([0-2][0-9]|3[01])-(0[1-9]|1[0-2])-[0-9]{4}"
    if(re.fullmatch(pattern,date)):
        return True
    
    return False

if __name__ == "__main__":
    print(valid_date("01-01-2026"))