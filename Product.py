
class PositiveNumber:
    def __set_name__(self,owner,name):
        self.name   ='_'+str(name)
        
    def __get__(self, instance, owner):
        return getattr(instance,self.name)
        
    def __set__(self, instance, value):
        if value<  0:
            raise ValueError("Price can't be negative")
        setattr(instance,self.name,value)
        
class Product:

    price = PositiveNumber()
    def __init__(self,product_id,name,price,quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def display_info(self):
        print(f"Product Id : {self.product_id}\nName: {self.name}\nPrice: {self.price}\nAvailable Quantity: {self.quantity}")
        
        