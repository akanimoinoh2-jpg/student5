class Person:
  def __init__(self, _name, phonenumber,password):
    self.__name=_name
    self.phonenumber = phonenumber
    self.password=password

  def get_name(self):
     return self.__name
  
class Salesman(Person):
    pass

    def displayinfo():
       print("the following are vital information")

    def attendance():
       print("status:present")

    def progress():
       print("progress:ongoing")

    def remark():
       print("remark:very good")

  

p1 = Person("john", 0x08077777777,"Doll55!")
Salesman.displayinfo()
Salesman.attendance()
Salesman.progress()
Salesman.remark()

print(p1.get_name())
