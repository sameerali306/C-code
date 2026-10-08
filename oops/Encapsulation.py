class Person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age

p1=Person("sameer",22) 
# print(p1.name)  # accessing public property
# print(p1.__age)  # accessing private property will give error       

class Student(Person):
    def __init__(self,name,age,marks):
        super().__init__(name,age)
        self.__marks=marks

    def get_marks(self):
        return self.__marks
    def get_parent_private_age(self):
        # Accessing using mangled name syntax
        return self._Person__age     


s1=Student("faria",20,90)
print(s1.get_marks())  # accessing private property of child class using getter function
print(s1.get_parent_private_age())  # accessing private property of parent class using getter function        