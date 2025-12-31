""" lst = []
list = ['string', 'creep',1222,23,2,33,True,'s']
for i in list:
    if (type(i) == int):
        lst.append(i)
    else:
        list.remove(i)
print(lst)
print(list) """
#Given a list of heterogeneous elements. Write a py script to remove all the non int values from the list.
l1=[1,2,3,'s',5.45,True,'a',5]
def intlist(lst):
    return [x for x in lst if type(x)==int]
print(intlist(l1))

l2= [2,3]
p =int(sum(l2) / len(l2))

#Write a python script to creat a list of first n Prime numbers
n = int(input("Enter a number :"))
l3 =[]
for i in range(2,n+1):
    for j in range(2,i):
        if i%j == 0:
            break
        else:
            l3.append(i)
    print(l3)

