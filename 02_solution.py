marks=int(input("enter your marks"))
if marks >100 :
    print("please verify your score")
    exit()
if marks >= 90:
    print("GRADE = A")
elif marks >= 80:
    print("GRADE = B")
elif marks >=70:
    print("GRADE = C")
elif marks >=60:
    print("pass")
elif marks <60:
    print("fail")