num=int(input("enter a number"))
is_prime=True
# is prime che dy da boolean variable dy
if num>1:
   for i in range(2,num):
    # for loop ba 2 wala ta number - one poray zee 
     if (num%i)==0:
        # aww ko da number divide show nu dy matlab da dy che da number prime na dy ok
        is_prime=False
        # true matlab dy che da number prime dy aww false matlab dy che da number prime na dy
print(is_prime,num)
