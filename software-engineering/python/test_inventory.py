from exercises import Inventory, Product

def test_add_product():
    """Add a product, output: product appears in inventory."""
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)

    inventory.add_product(product)

    assert 101 in inventory.products
    assert inventory.products[101] is product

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

    assert product is searched_product

    fake_product = inventory.search_product(102)

    assert fake_product is None

def test_update_quantity():
    """Update quantity	Quantity changes to the requested amount.
    #Update negative quantity	Original quantity remains unchanged."""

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
    assert product.quantity == 10

def test_remove_product():
    """Removing product, output: Product no longer exists."""
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)
    inventory.add_product(product)

    assert inventory.remove_product(101) == True
    assert inventory.remove_product(210) is False # test for removing nonexistent product
    assert inventory.products == {} # checking if remove product results in empty dict

def test_inventory_value():
    """Calculate inventory value	Returns the correct combined value."""
    inventory = Inventory()
    product = Product(101, "Laptop", 1200.00, 5)
    product2 = Product(102, "iPhone", 1000.00, 10)
    inventory.add_product(product)
    inventory.add_product(product2)

    assert 16000 == inventory.total_inventory_value()
    inventory.remove_product(102)
    assert 6000 == inventory.total_inventory_value()

def test_empty_inventory(capsys):
    """Empty inventory	Total value returns 0."""
    inventory = Inventory()
    assert inventory.products == {}

    inventory.view_products()
    captured = capsys.readouterr()

    assert "Inventory is currently empty" in captured.out
    assert inventory.total_inventory_value() == 0.0
