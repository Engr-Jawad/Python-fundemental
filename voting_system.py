
age=int(input("enter your age"))
if age <0:
    print("please verify your age")
    exit()
elif (age<18):
    print("you cannot vote")
elif age >18:
    print("you can vote")
