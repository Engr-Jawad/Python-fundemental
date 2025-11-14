num1=int(input("enter ist number"))
num2=int(input("enter 2nd number"))
num3=int(input("enter 3rd number"))
def max_three(num1,num2,num3):
    max=0
    if num1>num2:
        max=num1
    elif num2>num3:
        max=num2
    else:
        max=num3
    return max
print("the max of three num is =",max_three(num1,num2,num3))



