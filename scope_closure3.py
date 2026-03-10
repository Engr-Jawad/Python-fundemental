def chai(x):
    def chai2(y):
        return x** y
    return chai2
a=chai(3) # da y pa zay da 3
b=chai(3) # da y pa zay da 3
print(a(2)) #da x pa zay da 2 mean da saqure 3*3=9
print(b(3)) # da x pa zay da 3 aww da 3 mean da cube dy 