class Animal:
    def __init__(self,name):
        self.name=name
    
    def speak(self,sound):
        return "some generic sound"

class Dog(Animal):
    def speak(self):
        return "woof"


class Cat(Animal):
    def speak(self):
        return "meo"

dog=Dog("jack ")
cat=Cat("princeses")

print(f"{dog.name},says  {dog.speak()}")
print(f"{cat.name} , says to {cat.speak()}")
        
    
        