# right angle triangle pattren of star
rows=int(input("enter the number of rows : "))
columns=int(input("enter the number of colums : "))
for i in range(rows):
    for j in range(i+1):
        print("*",end=" ")
    print()