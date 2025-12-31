year = int(input("Enter the Year:"))

if (year % 4 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year,"It is a Leap Year")
else:
    print(year,"It is not a Leap Year")