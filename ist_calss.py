class CAR:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    def full_name(self):
        return f"{self.brand} {self.model}"
        
my_car=CAR("toyaota","vigo")
print(my_car.model)
print(my_car.brand)
my_car2=CAR("BMW","I7 SERIES ")
print(my_car2.brand)
print(my_car2.model)
print("\n")

#  was ba da monga da full name function pa zarya call ku 
print("with the help of full name function in class\n")
print(my_car.full_name())