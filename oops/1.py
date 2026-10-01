class student:
    def __init__(self,name ,marks):
        self.name=name
        self.marks=marks

    def fullInfo(self):
        return f"{self.name} and {self.marks}"

result=student("sameer ali",23)
print(result.fullInfo())    