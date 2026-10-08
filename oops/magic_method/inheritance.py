class Parent:
    def __init__(self,fname,lname):
        self.fname =fname
        self.lname=lname

    def __repr__(self): 
        return f"Parent('{self.fname}', '{self.lname}')"   

p1=Parent("sameer ","khan") 
print(p1)


class Child(Parent):
    # here the repr function of the child override the property and the function of the parent
    def __repr__(self):
        return f"Child('{self.fname}', '{self.lname}')"

    def __repr__(self):
        return super().__repr__()  # calling the parent class repr function

c1=Child("faria ","hussain") 
print(c1)
