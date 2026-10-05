# the __lt__ method is used to compare two objects of the same class. it is used to compare the age of two persons. if the age of the first person is less than the age of the second person it will return True otherwise it will return False
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __lt__(self, other):
    return self.age < other.age

p1 = Person("Emil", 22)
p2 = Person("Tobias", 19)

print(p1 < p2)