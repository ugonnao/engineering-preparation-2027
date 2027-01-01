class Product:
    """Class Product that keeps track all the type of items we have in inventory"""
    # constructor that initializes instance attributes
    def __init__(self, product_id, name, price, quantity):
        if product_id < 0 or price < 0 or quantity < 0:
            raise ValueError("Value must be a positive number")
        if name == "":
            raise ValueError("Name should not be empty")
        # validate data at the point where it enters your system.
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
        """Initializes an inventory dict of products with the product id as the key
        and the product object as the value"""

        self.products = {}

    def add_product(self, prod: Product):
        """Add a product to the inventory list"""

        if prod.product_id not in self.products:
            self.products[prod.product_id] = prod
            print(f"Product {prod.product_id} has been added to inventory.")
            return True
        else:
            print(f"Product {prod.product_id} is already in inventory.\n")
            return False

    def view_products(self):
        """Display all products"""
        if not self.products:
            print("Inventory is currently empty")
            return

        for prod in self.products.values():
            print(f"Product ID: {prod.product_id}\nName: {prod.name}\n" 
                  f"Price: ${prod.price:.2f}\nQuantity: {prod.quantity}\n" 
                  f"Total Value: ${prod.total_value():.2f}\n")

    def update_quantity(self, prod_id: int, new_quantity: int):
        """Update product stock"""
        if new_quantity < 0: # No negative stock
            print("Invalid Quantity: No negative values")
            return False

        if prod_id in self.products: # product exists in inventory
            self.products[prod_id].quantity = new_quantity
            print("Quantity updated")
            return True
        else: # product doesn't exist in inventory
            print(f"Product ID: {prod_id} does not exist in inventory")
            return False

    def remove_product(self, prod_id: int):
        """Remove a product"""
        if prod_id in self.products:
            del self.products[prod_id]
            print(f"Product ID: {prod_id} has been removed successfully.")
            return True
        else:
            print(f"Product ID: {prod_id} does not exist in inventory")
            return False

    def search_product(self, prod_id: int):
        if prod_id in self.products:
            print("Product Found!")
            product = self.products[prod_id]
            print(f"Product ID: {prod_id}\nName: {product.name}\n" 
            f"Price: ${product.price:.2f}\nQuantity: {product.quantity}\n" 
            f"Total Value: ${product.total_value():.2f}\n")
            return product
        else:
            print(f"Product ID: {prod_id} does not exist in inventory")
            return None

    def total_inventory_value(self):
        total_value = 0.00
        for prod in self.products.values():
            total_value = total_value + prod.total_value()
        return total_value


    
product1 = Product(1, "Laptop", 1200.00, 5)
product2 = Product(2, "iPhone", 1000.0, 10)
product3 = Product(3, "Mouse", 25.0, 5)


inventory = Inventory()
inventory.view_products()
inventory.add_product(product1)
inventory.add_product(product2)
inventory.add_product(product3)
print(inventory.total_inventory_value())

#inventory.update_quantity(product1.product_id, 10)
#inventory.update_quantity(301, 10)
#inventory.update_quantity(1, -10)
#print(product1.quantity)
#inventory.update_quantity(product1.product_id, 0)
#print(product1.quantity)
# inventory.remove_product(2)
#inventory.search_product(1)
