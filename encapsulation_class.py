class car:
    def __init__(self ,brand ,name):
        # dalta da brand attribute che da private dy 
        # che kam attribute private kay nu aghay na mah kay ba dwa underscore lagay okay 
        self.__brand=brand
        self.name=name
    def get_brand(self):
        return self.__brand
    def fullname(self):
        return f"{self.brand} {self.name}"
class electriccar(car):
    def __init__(self,brand,name,battery_size):
        super().__init__(brand,name)
        self.battery_size=battery_size
    def fullinfo(self):
        return f"{self.brand} { self.name} {self . battery_size}"
my_car=electriccar("bmw","s class",543)

print(my_car.name)
print(my_car.battery_size)
print(my_car.get_brand())
