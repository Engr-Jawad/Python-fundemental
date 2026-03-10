print("1. dog")
print("2.cat")
species=str(input("enter cat or dog"))
age=int(input("enter age of the species"))
if species=="dog":
    if age<2:
        print("puppy food")
elif species=="cat":
    if age>5:
        print("senior cat food")
    elif age<5:
        print("junior cat food")

     
else :
    print("invalid species")

