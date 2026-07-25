class Product:

     def __init__(self,product_id,name,price,expire_date):
          self.product_id = product_id
          self.name = name
          self.price = price
          self.expire_date = expire_date

     def display_info(self):
          print(f"Product ID : {self.product_id}")
          print(f"Product Name : {self.name}")
          print(f"Product price : {self.price}")  
          print(f"product expire date : {self.expire_date}")  
      




