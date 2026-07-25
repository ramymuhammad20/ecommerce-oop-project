from product import Product
from ProductCatalog import ProductCatalog
from inventory import Inventory
from cart import Cart
from customer import Customer
from order import Order


def print_test_title(test_number, title):

    print("\n")
    print("=" * 60)
    print(f"TEST {test_number}: {title}")
    print("=" * 60)


# ============================================================
# TEST 1: CREATE PRODUCTS
# ============================================================

print_test_title(1, "CREATE PRODUCTS")

product1 = Product(
    1,
    "Laptop",
    25000,
    None
)

product2 = Product(
    2,
    "Phone",
    15000,
    None
)

print("Products created successfully.")


# ============================================================
# TEST 2: CREATE PRODUCT CATALOG
# ============================================================

print_test_title(2, "CREATE PRODUCT CATALOG")

catalog = ProductCatalog()

catalog.add_product(product1)
catalog.add_product(product2)

print("\n--- PRODUCTS IN CATALOG ---")

catalog.display_products()


# ============================================================
# TEST 3: CREATE INVENTORY
# ============================================================

print_test_title(3, "CREATE INVENTORY")

inventory = Inventory(catalog)

print("Inventory created successfully.")


# ============================================================
# TEST 4: ADD STOCK
# ============================================================

print_test_title(4, "ADD STOCK")

inventory.add_stock(1, 10)
inventory.add_stock(2, 5)

print("Stock added successfully.")


# ============================================================
# TEST 5: DISPLAY INVENTORY
# ============================================================

print_test_title(5, "INVENTORY BEFORE PURCHASE")

inventory.view_stock(1)
inventory.view_stock(2)


# ============================================================
# TEST 6: CREATE CUSTOMER
# ============================================================

print_test_title(6, "CREATE CUSTOMER")

customer = Customer(
    1001,
    "Ramy",
    "ramy@example.com",
    "01000000000"
)

customer.display_info()


# ============================================================
# TEST 7: CREATE CART
# ============================================================

print_test_title(7, "CREATE CART")

cart = Cart(
    inventory,
    catalog
)

customer.cart = cart

print("Cart created and assigned to customer.")


# ============================================================
# TEST 8: ADD PRODUCTS TO CART
# ============================================================

print_test_title(8, "ADD PRODUCTS TO CART")

cart.add_product(1, 2)
cart.add_product(2, 1)


# ============================================================
# TEST 9: DISPLAY CART
# ============================================================

print_test_title(9, "CART BEFORE CHECKOUT")

cart.display_cart()


# ============================================================
# TEST 10: CART TOTAL PRICE
# ============================================================

print_test_title(10, "CART TOTAL PRICE")

print(f"Cart Total Price : {cart.get_total_price()}")


# ============================================================
# TEST 11: CREATE ORDER
# ============================================================

print_test_title(11, "CREATE ORDER")

order = Order(
    1,
    customer.customer_id,
    cart
)

print("Order created successfully.")
print(f"Initial Status : {order.status}")


# ============================================================
# TEST 12: CHECKOUT
# ============================================================

print_test_title(12, "CHECKOUT")

order.checkout()


# ============================================================
# TEST 13: DISPLAY ORDER AFTER CHECKOUT
# ============================================================

print_test_title(13, "ORDER AFTER CHECKOUT")

order.display_order()


# ============================================================
# TEST 14: VERIFY CART WAS CLEARED
# ============================================================

print_test_title(14, "CART AFTER CHECKOUT")

if not cart.items:

    print("The cart is empty.")

else:

    cart.display_cart()


# ============================================================
# TEST 15: VERIFY INVENTORY AFTER CHECKOUT
# ============================================================

print_test_title(15, "INVENTORY AFTER CHECKOUT")

inventory.view_stock(1)
inventory.view_stock(2)


# ============================================================
# TEST 16: SNAPSHOT TEST
# ============================================================

print_test_title(
    16,
    "ORDER SNAPSHOT AFTER CART WAS CLEARED"
)

print("Cart has been cleared.")

print("Displaying Order from OrderItems Snapshot:")

order.display_order()


# ============================================================
# TEST 17: VERIFY ORDER DATA
# ============================================================

print_test_title(17, "VERIFY ORDER DATA")

print(f"Order ID       : {order.order_id}")
print(f"Customer ID    : {order.customer_id}")
print(f"Status         : {order.status}")
print(f"Total Price    : {order.total_price}")
print(f"Order Items    : {len(order.order_items)}")


# ============================================================
# TEST 18: EMPTY CART CHECKOUT
# ============================================================

print_test_title(18, "CHECKOUT EMPTY CART")

empty_cart = Cart(
    inventory,
    catalog
)

empty_order = Order(
    2,
    2,
    empty_cart
)

empty_order.checkout()


# ============================================================
# TEST 19: FAILED CHECKOUT
# PRODUCT UNAVAILABLE
# ============================================================

print_test_title(
    19,
    "FAILED CHECKOUT - PRODUCT UNAVAILABLE"
)

failed_cart = Cart(
    inventory,
    catalog
)

failed_cart.add_product(
    1,
    100
)

failed_order = Order(
    3,
    3,
    failed_cart
)

print("Attempting checkout...")

failed_order.checkout()


# ============================================================
# TEST 20: VERIFY FAILED ORDER
# ============================================================

print_test_title(20, "VERIFY FAILED ORDER")

print(f"Status      : {failed_order.status}")
print(f"Order Items : {len(failed_order.order_items)}")
print(f"Total Price : {failed_order.total_price}")


# ============================================================
# TEST 21: VERIFY INVENTORY AFTER FAILED CHECKOUT
# ============================================================

print_test_title(
    21,
    "INVENTORY AFTER FAILED CHECKOUT"
)

inventory.view_stock(1)


# ============================================================
# TEST 22: REMOVE PRODUCT FROM CART
# ============================================================

print_test_title(22, "REMOVE PRODUCT FROM CART")

test_cart = Cart(
    inventory,
    catalog
)

test_cart.add_product(1, 2)
test_cart.add_product(2, 1)

print("\n--- CART BEFORE REMOVING PRODUCT ---")

test_cart.display_cart()

print("\n--- REMOVE LAPTOP ---")

test_cart.remove_product(1)

print("\n--- CART AFTER REMOVING PRODUCT ---")

test_cart.display_cart()


# ============================================================
# TEST 23: UPDATE CART QUANTITY
# ============================================================

print_test_title(23, "UPDATE CART QUANTITY")

test_cart.update_quantity(
    2,
    2
)

print("\n--- CART AFTER UPDATING PHONE QUANTITY ---")

test_cart.display_cart()


# ============================================================
# TEST 24: CATALOG SEARCH
# ============================================================

print_test_title(24, "SEARCH PRODUCT IN CATALOG")

found_product = catalog.find_product_by_id(1)

if found_product:

    print("Product found:")

    found_product.display_info()

else:

    print("Product not found.")


# ============================================================
# TEST 25: PRODUCT NOT FOUND
# ============================================================

print_test_title(25, "SEARCH FOR NON-EXISTING PRODUCT")

not_found_product = catalog.find_product_by_id(999)

if not_found_product:

    not_found_product.display_info()

else:

    print("Product not found in catalog.")


# ============================================================
# FINAL RESULT
# ============================================================

print("\n")
print("=" * 60)
print("ALL PROJECT TESTS FINISHED")
print("=" * 60)