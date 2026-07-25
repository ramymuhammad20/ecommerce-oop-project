from cart import Cart
from order_item import OrderItem
from datetime import datetime
from employee_reader import is_employee


class Order:

    def __init__(self, order_id, customer_id, cart: Cart):
        self.order_id = order_id
        self.customer_id = customer_id
        self.cart = cart
        self.total_price = None
        self.status = "Pending"
        self.order_date = datetime.now() 
        self.order_items = []

    def display_order(self):

        print("=" * 40)
        print("ORDER DETAILS")
        print("=" * 40)

        print(f"Order ID    : {self.order_id}")
        print(f"Customer ID : {self.customer_id}")
        print(f"Order Date  : {self.order_date}")
        print(f"Status      : {self.status}")
        print("=" * 40)

        for item in self.order_items:

          print(f"Product ID   : {item.product_id}")
          print(f"Product Name : {item.product_name}")
          print(f"Unit Price   : {item.unit_price}")
          print(f"Quantity     : {item.quantity}")
          print(f"Subtotal     : {item.subtotal}")

          print("-" * 40)

        print(f"Total Price  : {self.total_price}")
        print("=" * 40)

    def checkout(self):
        if not self.cart.items:
            print("The cart is empty")
            return
        if is_employee(self.customer_id):
            print("Customer is an employee.")
        else:
           print("Customer is not an employee.")

        for item in self.cart.items:
            product = item["product"]
            quantity = item["quantity"]
            product_available = self.cart.inventory.is_available(product.product_id,quantity)
            if not product_available:
                print(f"product name : {product.name} is not available right now.")
                return

        for item in self.cart.items:

            product = item["product"]
            quantity = item["quantity"]

            order_item = OrderItem(
           product_id=product.product_id,
           product_name=product.name,
           unit_price=product.price,
           quantity=quantity
        )

            self.order_items.append(order_item)
            
        self.total_price = 0

        for item in self.order_items:
         self.total_price += item.subtotal

        

        for item in self.cart.items:
            product  = item["product"]
            quantity = item["quantity"]   
            self.cart.inventory.decrease_stock(product.product_id,quantity)  
            
        self.status = "Confirmed"
       # self.cart.items.clear()   
        self.clear_cart()


           







    def clear_cart(self):
        self.cart.items.clear()