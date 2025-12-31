#Generator : mujhe basically yeh aisa laga hai ki python ko faltu ka memory waste na karna tha isiiye
#generator ya phir yield funciton ka ijaad hua , toh isme hum function ko ek baar call kar sakte hai 
#jaise hi ek baar woh print hua 
# ---> It is basically used inorder to get less space invovled by a python program in memorr.
# ===> python mein ek time pe ek hi chij function yield kare uske liye use kiya jata tha

import sys

"""def creater():
    list =[]
    for i in range(1,201):
        list.append(i)
        i = i + 1
    return list """
    
    
"""print(creater())
z= sys.getsizeof(list)
print(z)
print([num + 10 for num in creater()])"""

def creater1():
    i = 1
    while i<= 200:
        yield i
        i +=1
        
print(creater1())
x= creater1()
print(next(x))




