print("1:sunny")
print("2: rainy")
print("3:snowy")
wheather=str.lower(input("enter wheather in the above \n"))

if wheather=="sunny":
    suggestion="GO FOR WALK"
elif wheather=="rainy":
    suggestion="read a book with the cup of tea"
elif wheather=="snowy":
    suggestion="build a snowman"
print(suggestion)
