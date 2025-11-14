n=int(input("enter a number"))
def sumto(n):
  s=0
  for i in range(0,n+1):
    s=s+i
  return s

print(sumto(n))