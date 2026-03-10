import math
class shape:
    def area():
        pass

class circle(shape):
    def __init__(self,rad):
        self.rad=rad

    def area(self):
        return math.pi*self.rad**2
    
class square(shape):
    def __init__(self,len):
        self.len=len
    def area(self):
        return self.len**2

if __name__=="__main__":
    cir=circle(5)
    print(f"your circel area is equall to  : {cir.area()}")
    squr=square(4)
    print(f"your square area is equalll to : {squr.area()}")