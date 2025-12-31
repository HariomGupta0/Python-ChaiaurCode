def print_kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")
   

print_kwargs(name ="Deadpool", power = "Reborn")
print_kwargs(power = "Tufaan")
print_kwargs(name = "Deadpool", power = "Reborn", Enemy = "Wolverin")
