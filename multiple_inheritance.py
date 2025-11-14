class car:
    def __init__(self,brand ,model):
        self.brand=brand
        self.model=model
    def getdata(self):
        return f"{self.brand} {self.model}"

class battery:
    def  batter (slef):
        return "this is battery classs"
class engine:
    def enginee (self):
        return "this is engine baby"
# multi level inheritance okay 
class car2(car,battery,engine):
    pass

my_new_car=car2("tesla","model s")
print(my_new_car.getdata())
print(my_new_car.batter())
print(my_new_car.enginee())
