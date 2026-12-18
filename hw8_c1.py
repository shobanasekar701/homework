# Challenge 1 — Rectangle


class Rectangle:
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
          raise ValueError("width and height must be positive")
        self.width = width
        self.height = height 

    # Calculate area
    def area(self):
        return self.width * self.height

    # Calculate perimeter
    def perimeter(self):
        return 2 * (self.width + self.height)

    # Check whether it is a square
    def is_square(self):
        return self.width == self.height

    # Display object representation
    def __repr__(self):
        return f"Rectangle({self.width}, {self.height})"


# Create three Rectangle objects
r1 = Rectangle(4, 3)
r2 = Rectangle(5, 5)
r3 = Rectangle(2.5, 8)

# Print rectangle details
for r in [r1, r2, r3]:
    print(r, r.area(), r.perimeter(), r.is_square())
try:
    r4 = Rectangle(0, 4)
except ValueError as e:
    print("Rejected:", e)
print('fianlly')
