class PERSON:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def fullinfo(self):
        return f"{self.name} {self.age}"

class teacher(PERSON):

     def __init__(self,name,age,subject,salary):
        super().__init__(name,age)
        self.subject=subject
        self.salary=salary

     def fullinfoo(self):
        return f"{self.name} {self.age} {self.subject} {self.salary}"

ist_teacher=teacher(" jawad",45," python",45099009)
print(ist_teacher.fullinfoo())
