class student:
    def __init__(self,name ,marks):
        self.name=name
        self.__marks=marks

    def fullInfo(self):
        return f"{self.name} and {self.get_marks()}"

    def set_marks(self,marks):
        self.__marks=marks

    def get_marks(self):
         return self.__marks    

class MoreInfo(student):
    def __init__(self,name ,marks,age):
        super().__init__(name ,marks)
        self.age=age

    def fullInfo(self):
            return f"I {self.name}.My age {self.age} and i got {self.get_marks()} marks"    


information=MoreInfo("faria hussain",20,20)
information.set_marks(90)
print(information.fullInfo())    

result=student("sameer ali",23)
print(result.fullInfo())  