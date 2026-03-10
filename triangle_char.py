size=int(input("ente number of rows "))
for i in range(size): #outer loop
    for j in range(i): #inner loop
        print(chr(65+j),end='') # 65 is equall to a 66=b 67=c
    print()