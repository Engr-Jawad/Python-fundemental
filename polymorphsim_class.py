class car:
    totalcar=0 # da ba mong ta total number of car show kee che sumra object jura shvee dee da car class okay aww pa car class electriccaar 
    # hum ra zee okay 
    def __init__(self ,brand ,name):
        # dalta da brand attribute che da private dy 
        # che kam attribute private kay nu aghay na mah kay ba dwa underscore lagay okay 
        self.brand=brand
        self.name=name
        car.totalcar+=1
    def get_brand(self):
        return self.brand
    def fullname(self):
        return f"{self.brand} {self.name}"
    def fuel_type(self):
        return "petrol or diesel"



class electriccar(car):
    def __init__(self,brand,name,battery_size):
        super().__init__(brand,name)
        self.battery_size=battery_size
    def fullinfo(self):
        return f"{self.brand} { self.name} {self . battery_size}"
    def fuel_type(self):
        return "electric charge"

car1=car("toyota ","corolla")
print(car1.fullname())

print(car1.fuel_type())

car2=electriccar("teslla","s class","85kwh")
print(car2.fullinfo())
print(car2.fuel_type())
car3=car("toyota","vigo")
print(car3.fullname())
print("tota car is equall to",car.totalcar)