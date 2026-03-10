
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
choice=int(input("enter your choice from 1__4 :"))
num=float(input("enter ist number :"))
num2=float(input("enter 2nd number :"))


if (choice == 1):
    print("addition = ",num+num2)
    
elif(choice == 2):
    print("subtraction = ",num-num2)
    
elif (choice == 3):
    print("multiplication = ",num*num2)
elif(choice==4):
    print("division = ",num/num2)
else :
    print("invalid choice")