from dataclasses import dataclass
import logging
# Part 1 — Predict the output
# Q1        
class A: 
    def __init__(self, x): 
        self.x = x 
a = A(3) 
b = A(5) 
a.x = 10 
print(a.x, b.x)
# (a)it will print 10 and 5 because a.x is changed to 10 and b.x remains 5

# Q2
class C: 
    count = 0 
    def __init__(self): 
        C.count += 1 
C() 
C() 
C() 
print(C.count)
# (a)it will print 3 because the count variable is a class variable and it is incremented each time an instance of the class is created.

# Q3
class P: 
    def __init__(self, n): 
        self.n = n 
    def __repr__(self): 
        return f"P({self.n})" 
print([P(1), P(2)])
# (a)it will print [P(1), P(2)] because the __repr__ method is called when the list is printed, and it returns the string representation of the object.

# Q4
class Q: 
    def __str__(self): 
        return "Q!" 
print(str(Q()) + "?")
#(a) it will print Q!? because the __str__ method is called when the object is converted to a string, and it returns "Q!". The + operator concatenates the string with "?".

# Q5
class R: 
    def __init__(self, w, h): 
        self.w = w 
        self.h = h 
    @property 
    def area(self): 
        return self.w * self.h 
r = R(2, 3) 
r.w = 10 
print(r.area)
# (a) it will print 30 because the area property calculates the area using the current values of w and h. After changing r.w to 10, the area becomes 10 * 3 = 30.

# Q6 (two results on one line)
class Animal: 
    def sound(self): 
        return "..." 
    def speak(self): 
        return "I say " + self.sound() 
class Dog(Animal): 
    def sound(self): 
        return "Woof" 
print(Dog().speak(), "|", Animal().speak())
# (a) it will print "I say Woof | I say ..." because the Dog class overrides the sound method, so when speak is called on a Dog instance, it uses the Dog's sound method. The Animal instance uses its own sound method which returns "...".

# Q7

class Base: 
    def __init__(self): 
        self.tags = ["base"] 

class Child(Base): 
    def __init__(self): 
        super().__init__() 
        self.tags.append("child") 

print(Child().tags)
# (a) it will print ['base', 'child'] because the Child class calls the Base class's __init__ method using super(), which initializes the tags list with "base". Then, "child" is appended to the list, resulting in ['base', 'child'].

# Q9

@dataclass 
class Pt: 
    x: int 
    y: int = 0 
print(Pt(1) == Pt(1, 0), Pt(2))
# it will print True Pt(x=2, y=0) because the dataclass automatically generates the __eq__ method, which compares the fields of the instances. Pt(1) and Pt(1, 0) have the same values for x and y, so they are considered equal. The second print statement creates a new Pt instance with x=2 and y=0, which is displayed as Pt(x=2, y=0).
# Q10 (how many lines appear?)
logging.warning("disk almost full") 
logging.info("job started")
# it will print 1 line: "WARNING:root:disk almost full" because the logging level is set to WARNING by default, so the info message will not be displayed.
# to display info we can set the logging level to INFO using logging.basicConfig(level=logging.INFO) before the logging statements.

