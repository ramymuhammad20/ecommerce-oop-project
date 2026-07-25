from inventory import Inventory
from ProductCatalog import ProductCatalog
class Cart:
    def __init__(self,inventory:Inventory,catalog:ProductCatalog):
        self.inventory = inventory
        self.catalog = catalog
        self.items = []

    def add_product(self,product_id,quantity): 
        if quantity <= 0:
           print("Quantity must be greater than zero.")
           return
        product = self.catalog.find_product_by_id(product_id)
        if product is None:
            print("Product not found in catalog.")
            return
        
        if not self.inventory.is_available(product_id, quantity):
            print("The requested quantity is not available.")
            return
        
        item ={
            "product":product,
            "quantity": quantity
        }
        self.items.append(item)


    def display_cart(self):
         
         if not self.items:
          print("The cart is empty.")
          return
         
         for item in self.items:     
            product = item["product"]
            quantity = item["quantity"]
            print(f"Product ID : {product.product_id}")
            print(f"Name       : {product.name}")
            print(f"Price      : {product.price}")
            print(f"Stock      : {self.inventory.stock[product.product_id]}")
            print(f"quantity   : {quantity}")
            print(f"subtotal   : {product.price * quantity}")
            print("-" * 30)    

    def get_total_price(self):
        total = 0.0
        for item in self.items:
             product = item["product"]
             quantity = item["quantity"]
             total += product.price * quantity
        return total     

    def remove_product(self,product_id):
        for item in self.items:
            if item["product"].product_id == product_id:
                self.items.remove(item)
                print("The product is succssfully delete.")
                return
        print("The products is not found.")    

    def update_quantity(self,product_id,new_quantity):
        if new_quantity <= 0:
            print("The new quantity must be greater than zero")
            return
        for item in self.items:
            if item["product"].product_id == product_id:
               if not self.inventory.is_available(product_id,new_quantity):
                   print("The requested quantity is not available")
                   return
               item["quantity"] = new_quantity
               print("succssfully update new quantity")
               return
        print("The product is not found in cart.")    
                    

        


        





