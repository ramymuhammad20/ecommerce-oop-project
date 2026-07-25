class OrderItem:

    def __init__(
        self,
        product_id,
        product_name,
        unit_price,
        quantity
    ):
        self.product_id = product_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.subtotal = unit_price * quantity

    def display_item(self):
        print(f"Product ID   : {self.product_id}")
        print(f"Product Name : {self.product_name}")
        print(f"Unit Price   : {self.unit_price}")
        print(f"Quantity     : {self.quantity}")
        print(f"Subtotal     : {self.subtotal}")