# without __str__ method when we want to print the object of the class it will print the memory address of the object instead of the actual value
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

p1=Person("Alice", 30)
# print(p1)  # Output: <__main__.Person object at 0x...>

# with __str__ method when we want to print the object of the class it will print the actual value instead of the memory address of the object
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

p2=Person("sameer ali", 20)   
print(p2)  # Output: Person(name=sameer ali, age=20)         