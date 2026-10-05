# the repr is the developer friendly representation of the object.on the other hand str is the user friendly representation of the object. if we want to print the object of the class it will print the memory address of the object instead of the actual value
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __repr__(self):
    return f"Person('{self.name}', {self.age})"

p1 = Person("Tobias", 25)
print(p1)