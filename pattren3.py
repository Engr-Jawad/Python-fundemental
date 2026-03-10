# right angle triangle pattren of number
rows=int(input("enter the number of rows: "))
columns=int(input("enter the number of columns : "))
for i in range(1,rows):
    for j in range(1,i+i):
        print(j,end=" ")
    print()