from product import Product
class ProductCatalog:

    def __init__(self):
        self.products:Product = []

    def add_product(self,product:Product):
        existing_product = self.find_product_by_id(product.product_id)
        if existing_product is not None:
             print("Product ID already exists.")
             return
        self.products.append(product)
        print("Product added successfully.")


    def display_products(self):

        if not self.products:
          print("No products found.")
          return

        for product in self.products:
          product.display_info()
          print("-" * 30)

    def find_product_by_id(self, product_id):

        for product in self.products:

          if product.product_id == product_id:
            return product
        return None

    
    def update_product(self,product_id):

        product = self.find_product_by_id(product_id)
        if product is None:
           print("product not found")
           return
        while True:
            new_name  = input("Enter new product name  : ").strip()
            if not  new_name: 
               print("Name cannot be empty.")
               continue
            break
        product.name = new_name
        
        while True:
             try:
               new_price = float(input("Enter new product price : "))

               if new_price <= 0.0:
                  print("Price must be greater than zero.")
                  continue
               break
             except ValueError:
                print("Please enter a valid number.")
        product.price = new_price

        while True:
              
                 new_expire_date = input("Enter new expire date : ").strip()
                 if not new_expire_date:
                     print("Expire date cannot be empty.")
                     continue
                 break
        product.expire_date = new_expire_date
              

        print("Product updated successfully.")
        

    def delete_product(self,product_id):
        product = self.find_product_by_id(product_id)
        if product is None:
           print("product not found")
           return
        self.products.remove(product)
        print("Product deleted successfully.")
            