class CAR:
    def __init__(self ,brand ,model):
        self.brand=brand
        self.model=model
    def full_name(self):
        return f"{self.brand} {self.model}"

# inheritance kee gee dalta da yew class sa properties ba bal class ta pass kee gee okay
# laka da car class properties brand aww model che monga electriccar class ta pass kra okay
class ElectricCar(CAR):

    def __init__(self,brand,model,battery_size):
      super().__init__(brand,model)
      self.battery_size=battery_size
    
    def full_info(self):
        return f"{self.brand} {self.model} {self.battery_size}"

my_electriccar= ElectricCar("TESLA","NEW CAR","5000")
print(my_electriccar.full_info())