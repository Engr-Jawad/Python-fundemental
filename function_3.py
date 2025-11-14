print("wellcome to area and circumference program")
import math
radius=int(input("enter radius"))
def circle(radius):
    area[0,4]=math.pi*radius**2
    cir[0,4]=2*math.pi*radius
    return area,cir
area,cir=circle(radius)
print("area =",area,"circum",cir)