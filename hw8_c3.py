from dataclasses import dataclass

# Challenge 3 — Inventory
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    qty: int

    @property
    def value(self):
        return self.price * self.qty


class Inventory:
    def __init__(self):
        self.products = {}

    # Add product
    def add_product(self, product):
        if product.name in self.products:
            raise ValueError(f"{product.name} already exists")

        self.products[product.name] = product

    # Remove product
    def remove_product(self, name):
        return self.products.pop(name, None)

    # Find product
    def find(self, name):
        return self.products.get(name)

    # Calculate total inventory value
    def total_value(self):
        return sum(product.value for product in self.products.values())

    # Find products with low stock
    def low_stock(self, threshold=10):
        return sorted(
            name
            for name, product in self.products.items()
            if product.qty < threshold
        )


# Create inventory
inventory = Inventory()

# Add products
inventory.add_product(Product("Mouse", 450, 120))
inventory.add_product(Product("Chair", 5999, 4))
inventory.add_product(Product("Cable", 150, 300))
inventory.add_product(Product("Lamp", 899, 7))

# Try adding duplicate product
try:
    inventory.add_product(Product("Mouse", 450, 120))
except ValueError as e:
    print("Rejected:", e)

# Print total value
print(f"Total value: {inventory.total_value():,.2f}")

# Print low stock products
print("Low stock:", inventory.low_stock())

# Find products
print(inventory.find("Cable"))
print(inventory.find("Desk"))

# Remove Cable
inventory.remove_product("Cable")

# Print remaining product count
print(len(inventory.products), "products left")