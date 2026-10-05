# Without __eq__(), two objects with identical values are still not considered equal:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Linus", 30)
p2 = Person("Linus", 30)

print(p1 == p2)

# Add a __eq__() method that defines that two objects are equal if the values are equal:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __eq__(self, other):
    return self.name == other.name and self.age == other.age

p1 = Person("Linus", 30)
p2 = Person("Linus", 30)

print(p1 == p2)
