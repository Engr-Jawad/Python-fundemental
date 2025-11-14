n1=int(input("enter ist number"))
n2=int(input("enter 2nd numebr"))

def add(n1,n2):
    result=n1+n2
    return result


def sub(n1,n2):
    result=n1-n2
    return result


def multi(n1,n2):
    result=n1*n2
    return result


def division(n1,n2):
    result=n1/n2
    return result
print("addition =",add(n1,n2))
print("subtraction =",sub(n1,n2))

print("multiplication +",multi(n1,n2))

print("divsion = ",division(n1,n2))
