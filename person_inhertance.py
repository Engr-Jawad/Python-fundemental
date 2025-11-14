class person:
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address


    def  get_person(self):
        return f"name : {self.name} age :{self.age} address : {self.address}"

class student(person):
    def __init__(self,name,age,roll,address):
        super().__init__(name,age,address)
        self.roll=roll
        

    def get_student(self):
        return f"name :{self.name} \n age: {self.age} \n roll number : {self.roll} \n   address : {self.address}"

class teacher(person):
    def __init__(self,name,age,subject, address):
        super().__init__(name,age,address)
        self.subject=subject

    def get_teacher(self):
        return f"names: {self.name} \n age : {self.age} \n subject : {self.subject} \n address : {self.address}"

print("teacher information ")
ist_teacher=teacher("zahid sir",30,"oops in cpp","shalbandi")
print(ist_teacher.get_teacher())



print("student information ")
ist_student=student("jawad ali",19,568899,"kalpani")
print(ist_student.get_student())