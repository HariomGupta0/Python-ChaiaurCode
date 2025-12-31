def Circle(radius):
    area = 3.14 * radius ** 2
    circumference = 2 * 3.14 * radius
    return area,circumference
      
a,c = Circle(3)
print("Area:",a, "Circumference:", c)