#from cart import Cart
class Customer:
    def __init__(self,customer_id,name,email,phone):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.cart = None

    def display_info(self):
        print(f"Customer ID : {self.customer_id}")    
        print(f"Customer Name : {self.name}")  
        print(f"Customer Email : {self.email}")  
        print(f"Customer phone : {self.phone}")  

