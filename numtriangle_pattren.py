row=int(input("enter number of rows"))
col=int(input("enter number of columns"))
num=0
for i in range(row):
     for j in  range(i+1):
        print(num,end='')
        num+=1
     print("\n")
print()
