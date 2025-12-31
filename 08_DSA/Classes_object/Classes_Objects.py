# solution 1
""" class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age 

    def show(self):
        return f"Name is{self.name} and Age { self.age}"
    

Employee= Person('Hanuman', 89)
print(Employee.show()) """

#soluton 2
""" class Circle:
    def __init__(self,radius):
        self.radius = radius

    def _getradius(self):
        return self.radius
    
    def _setradius(self ,x):
        self.radius = x
    
    def getarea(self):
        return 3.14 * self.radius * self.radius
    
    def getcircumference(self):
        return 2 * 3.14 * self.radius
    
Circle_One = Circle(10)
print(Circle_One._getradius())

Circle_One._setradius(5)
print(Circle_One.radius)
print(Circle_One.getarea())
print(Circle_One.getcircumference()) """

#solution 3
class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    
    def setDimensions(self,l,b):
        self.length = l
        self.breadth = b

    def showDimensions(self):
        return f"{self.breadth} {self.length}"
    
    def getArea(self):
        return self.length * self.breadth
    
R1 = Rectangle(2,3)
print(R1.length)
print(R1.breadth)
print(R1.setDimensions(5,5))
print(R1.showDimensions())
print(R1.getArea())

        