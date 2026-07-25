from ProductCatalog import ProductCatalog
class Inventory:
    def __init__(self,catalog:ProductCatalog):
        self.catalog = catalog
        self.stock ={}

    def add_stock(self,product_id,quantity):
        product = self.catalog.find_product_by_id(product_id)   
        if product is None:
            print("The product is not found in the catalog.")
            return
        if quantity <= 0:
            print("The quantity must be greater than zero.")
            return
        if product_id in self.stock:
            self.stock[product_id] += quantity
        else:
            self.stock[product_id] = quantity    

    def decrease_stock(self, product_id, quantity):
        product = self.catalog.find_product_by_id(product_id)   
        if product is None:
            print("The product is not found in the catalog.")
            return
        if quantity <= 0:
            print("The quantity must be greater than zero.")
            return
        if product_id in self.stock:
             if self.stock[product_id] < quantity:
                  print("The quantity cannot be greater than the product stock.")
                  return
             else:
                  self.stock[product_id] -= quantity 
        else:
             print("The product must be exit in inventory first.")  
             return            

    def remove_stock(self,product_id):
         product = self.catalog.find_product_by_id(product_id)   
         if product is None:
            print("The product is not found in the catalog.")
            return
         if product_id  in self.stock:
             del self.stock[product_id]
             print("Product removed from inventory successfully.")    
         else:
             print("product not found in inventory.")    

    def view_stock(self,product_id):
         product = self.catalog.find_product_by_id(product_id)   
         if product is None:
            print("The product is not found in the catalog.")
            return
         if product_id in self.stock:
             print(f"{product_id} has quantity = {self.stock[product_id]}")  
         else:  
             print("product not found in inventory.")            


    def is_available(self,product_id,quantity):
          product = self.catalog.find_product_by_id(product_id)   
          if product is None:
            print("The product is not found in the catalog.")
            return False
          if quantity <= 0:
              print("The quantity must be greater than zero")
              return False
          if product_id in self.stock:
                quantity_stock = self.stock[product_id]
                if  quantity_stock >= quantity:
                    return True
                else:
                    return False
          else:  
            print("product not found in inventory.")  
            return False    
                
                     