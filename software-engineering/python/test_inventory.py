import unittest
from exercises import Inventory, Product

def test_add_product():
    """Add a product, output: product appears in inventory."""
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)

    inventory.add_product(product)

    assert 101 in inventory.products

def test_duplicate_id():
    """Add duplicate ID, output: Duplicate is rejected."""
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)
    product2 = Product(101, "Mouse", 25.00, 6)

    value = inventory.add_product(product)
    value2 = inventory.add_product(product2)

    assert value == True
    assert value2 == False

def test_search_product():
    "Search existing product, output: Returns the correct Product object."
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)
    inventory.add_product(product)

    searched_product = inventory.search_product(101)

    assert product == searched_product

    fake_product = inventory.search_product(102)

    assert fake_product == None

def test_update_quantity():
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)
    inventory.add_product(product)

    value = inventory.update_quantity(101, 10)

    assert value == True
    assert product.quantity == 10

    value2 = inventory.update_quantity(201, 5)
    assert value2 == False

    value = inventory.update_quantity(101, -2)
    assert value == False




#Search existing product	Returns the correct Product object.
#Search nonexistent product	Returns None.
#Update quantity	Quantity changes to the requested amount.
#Update negative quantity	Original quantity remains unchanged.
#Remove product	Product no longer exists.
#Calculate inventory value	Returns the correct combined value.
#Empty inventory	Total value returns 0.