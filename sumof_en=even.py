#da for loop ba zamong sara da 10 poray larshee 
#sum variable ma da zero na intillize karay dy
#aww ko number pa 2 divide show nu da even number day
#aw da even number pa sum variable kay jama shee
numbers=int(input("enter number"))
sum=0
for num in  range(numbers+1):
    if num%2==0:
        sum+=num
print("sumof even",sum) 