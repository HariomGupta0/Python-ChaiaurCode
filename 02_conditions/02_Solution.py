age = int(input("Enter your Age:"))
day = input("On what day we want to watch movie")
price = 12 if age>= 18 else 8

if day == 'Wednesday':
    price = price -2

print("Your ticket price is $",price)