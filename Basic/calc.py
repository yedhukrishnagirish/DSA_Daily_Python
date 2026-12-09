
from add import add

def minus(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b !=0:
        return a/b
    else:
        return None

def calc():
    print(add(9,5))
    print(minus(6,9))
    print(mul(5,9))
    print(div(4,1))

if __name__=="__main__":
    calc()