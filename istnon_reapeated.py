string=str(input("enter string"))
for char in string:
    # da print(char) ba tol  cahracter print kee pa screen che kam user enter karay yee
    print(char)
    # .count za mong sara method dy che check non reapeated charcter in string
    # ==1 matlab da dy che da character one time yee pa string kay nu bye ye retrun ku ba
    if string.count(char)==1:
       print("char is : ",char) 
    #    da break matlab da dy che kala zamong sara non reapeated cahracter maylaw shee nu byee nur loop ma chala wa
       break      