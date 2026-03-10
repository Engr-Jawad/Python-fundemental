age=int(input("enter your age"))
if age < 13 :
    print("child")
elif age < 18 :
    print("teenager")
elif age < 60:
    print("adult")
elif age > 60:
    print("senior")
else :
    print("old")