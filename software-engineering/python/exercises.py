class Product:
    """Class Product that keeps track all the type of items we have in inventory"""
    # constructor that initializes instance attributes
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_value(self):
        """calculates the total inventory value of that product"""
        return self.price * self.quantity

class Inventory:
    """Manages multiple products."""

    def __init__(self):
        self.products = {}

    def add_product(self, prod: Product):
        if prod.product_id not in self.products:
            self.products[prod.product_id] = prod
            print(f"Product {prod.product_id} has been added")
        else:
            print("Product already in Inventory\n")
            


    
product1 = Product(1, "Laptop", 1200.00, 5)
print(product1.name)
print(product1.total_value())

inventory = Inventory()
inventory.add_product(product1)
print("added")
inventory.add_product(product1)
