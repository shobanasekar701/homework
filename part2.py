# Part 2 — Spot the bug

# Bug 1 — should print Item.
class Item: 
    def __init__(self, name): 
        self.name = name 

    def label(self): 
        return "Item" 

print(Item("pen").label())
# (a) The bug is that the label method is missing the self parameter.Item.label() takes 0 positional arguments but 1 was given
# (b) The fix is to add self as a parameter to the label method.

# Bug 2 — should print Chennai.

class Customer: 
    def __init__(self, name, city): 
        self.name = name 
        self.city = city 

print(Customer("Asha", "Chennai").city)
# (a)AttributeError: 'Customer' object has no attribute 'city'
# (b) The bug is that the instance variables are not being set correctly in the __init__ method. The parameters name and city are being assigned to themselves instead of to the instance variables.

# Bug 3 — should print 6.
class Vehicle: 
    def __init__(self, wheels): 
        self.wheels = wheels 
class Bus(Vehicle): 
    def __init__(self, wheels, seats): 
        super().__init__(wheels)
        self.seats = seats 
# print(Bus(6, 40).seats)
bus = Bus(6,40)
# (a) AttributeError: 'Bus' object has no attribute 'wheels'
#         super().__init__(wheels)


# Bug 4 — each cart should hold only its own items, so this should print ['pen'] ['book'].
class Cart:
    def __init__(self):
     self.items = []
    
    def add(self, item): 
        self.items.append(item) 

c1 = Cart() 
c2 = Cart() 
c1.add("pen") 
c2.add("book") 
print(c1.items, c2.items)
# (a) It will print ['pen', 'book'] ['pen', 'book'] because the items list is a class variable, so it is shared among all instances of the Cart class. When an item is added to one instance, it is also added to the other instance.
# (b) The fix is to make items an instance variable by initializing it in the __init__ method of the Cart class.