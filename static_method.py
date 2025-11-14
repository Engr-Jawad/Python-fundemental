class car:
    def __init__(self,name,brand,model):
        self.name=name
        self.__brand=brand
        self.__model=model



    def getdata(self):
        return f"{self.name} {self.__brand} {self.__model}"
# static member function matlab da dy che da function da objecct pa level na yee da classs pa level yee 
# ko yew object hum na jora hu da function maonga call kawal shu da class num aww dot pa zarya banday 


    @staticmethod # da decorators dee which enhance the functionallity of a function okay

    def general_info():
        return "cars help to people in transport from one place from to other place"
    def get_brand(self):
        return self.__brand



    @property # da decorator dy okay  aww che bal sok da direct na shee access kawalay ku sok acess kee che da function pa zarya access kee
    def get_model(self):
         return self.__model

class electriccar(car):


    def __init__(self,name,brand,model):
        super().__init__(name,brand)
        self.model=model


    def getinfo(self):
        return f"{self.name}{self.brand}{self.model}"


# print(car.general_info())
car1=car("coroola","toyota","2020")
print(car1.get_brand())

print(car1.getdata())
# car1.get_model="2030"
print(car1.get_model)
print(car1.getdata())
# dalta za da object check koma che da da kam class sara taluq satee ok 
# da insatance function pa zarya banday okay
print(isinstance(car1,car))
#  ko da result true ragahy nu day matlab da dy che da car1 da car class object dy okay



    