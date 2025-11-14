def fun(y):
    def fun2(x):
        return y ** x
    return fun2
    
a=fun(2)
b=fun(3)
print(a(3))
print(b(3))
