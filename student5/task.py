class Futurelabs:
    def __init__(self, name,skill,remark,age):
        self.name=name
        self.skill=skill
        self.remark=remark
        self.age=age

    def register(self):
        print(f"{self.name} is a student of future labs, is in {self.skill} department") 

class student2 (Futurelabs):   
    def register():
        print("attendclass")

class student3(Futurelabs):
    def register():
        print("coding") 

print("Futurelabs student information")

#creating object
Futurelabs1= Futurelabs("John", "backend deveolopment" ,"excellent", 20) 

Futurelabs1.register()
student2.register()
student3.register()
print()
print("The main informations:")
print(Futurelabs1.name)
print(Futurelabs1.skill)
print(Futurelabs1.remark)
print(Futurelabs1.age)






    





        