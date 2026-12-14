def is_closing_bracket(s,cl,index,operator_stack,op):
    if(len(operator_stack)!=0):
        temp  = operator_stack.pop()
        if(op != temp):
            return False
        else:
            return True
    else:
        return False
        
    

def is_valid(s):
    if(len(s)%2 ==1):
        return False
    operator_stack = []
    
    index = 0
    while index<len(s):
        if s[index] =="[" or s[index] =="(" or s[index] =="{" :
            operator_stack.append(s[index])
            
        if s[index] =="]":
             if not is_closing_bracket(s,"]",index,operator_stack,"["):
                return False
            
        if s[index] =="}" :
            if not is_closing_bracket(s,"}",index,operator_stack,"{"):
                return False
            
        if s[index] ==")" :
            if not is_closing_bracket(s,")",index,operator_stack,"("):
                return False
            
        index +=1
        
    if(len(operator_stack)==0):
        return True
    return False


if __name__ == "__main__":
    
    print(is_valid("([{}])"))      # True

    # # # Normal cases
    print(is_valid("()"))          # True
    print(is_valid("()[]{}"))      # True
    print(is_valid("([{}])"))      # True
    print(is_valid("{[]}"))        # True
    print(is_valid("(]"))          # False
    print(is_valid("([)]"))        # False

    # Single character
    print(is_valid("("))           # False
    print(is_valid("]"))           # False

    # Unmatched brackets
    print(is_valid("(()"))         # False
    print(is_valid("())"))         # False
    print(is_valid("((("))         # False
    print(is_valid("]]]"))         # False

    # Incorrect order
    print(is_valid(")("))          # False
    print(is_valid("}{"))          # False
    print(is_valid("[(])"))        # False

    # Nested brackets
    print(is_valid("((()))"))      # True
    print(is_valid("({[]})"))      # True
    print(is_valid("(([]){})"))    # True
    print(is_valid("(([])}"))      # False

    # Additional boundary case (outside original constraints)
    print(is_valid(""))            # True

    # Large inputs
    print(is_valid("(" * 5000 + ")" * 5000))  # True
    print(is_valid("(" * 10000))             # False