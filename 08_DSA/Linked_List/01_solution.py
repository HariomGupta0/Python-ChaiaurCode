class Node:
    def __init__(self,item=None,next=None):
        self.item = item
        self.next = next 

class SLL:
    def __init__(self,start=None):
        self.start = start

    def is_empty(self):
        return self.start == None

    def insert_at_start(self,data):
        p = Node(data,self.start)
        self.start = p

    def insert_at_last(self,data):
        k= Node(data)
        if not self.is_empty():
            temp = self.start
            while temp.next is not None:
                temp = temp.next 
            temp.next = k
        else:
            self.start = k

    def search(self,data):
        temp = self.start
        while temp is not None:
            if temp.item == data:
                return temp             
            temp = temp.next   
        return None
    
    def insert_after(self,temp,data):
        if temp is not None:
            n = Node(data,temp.next)
            temp.next = n  

    def print_list(self):
        temp = self.start
        while temp is not None:
            print(temp.item, end = ' ')
            temp = temp.next

    def delete_first(self):
        if self.start is not None:
            self.start = self.start.next

    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start = None
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.next = None
    
    def delete_item(self,data):
        if self.start == None:
            pass
        elif self.start.next is None:
            if self.start.next == data:
                self.start = None
        else:
            temp = self.start
            if temp.item == data:
                self.start = temp.next
            while temp.next is not None :
                if temp.next.item == data:
                    temp.next = temp.next.next
                    break
                temp = temp.next
    def __iter__(self):
        return SLLIterator            
class SLLIterator:
    def __init__(self,start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.item
        self.current = self.current.next
        return data
#driver code
myList = SLL()
myList.insert_at_start(20)
myList.insert_at_start(30)
myList.insert_at_last(40)
myList.insert_after(myList.search(20), 24)
myList.print_list()
myList.delete_item(40)
print()
myList.print_list()
