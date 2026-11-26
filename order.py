
import random

class PositiveNumber:
    def __set_name__(self,owner,name):
        self.name   ='_'+str(name)
        
    def __get__(self, instance, owner):
        return getattr(instance,self.name)
        
    def __set__(self, instance, value):
        if value<  0:
            raise ValueError("Price can't be negative")
        setattr(instance,self.name,value)
        

class Order:
    def __init__(self,customer,status= "pending"):
        self.customer = customer
        self.items = {}
        self.status = status
        self.order_id  = random.randrange(1000,2000)
        self.sum=0
    def add_product(self,product):
            if product in self.items.keys():
                if product.quantity+self.items[product]>product.quantity:
                    raise ValueError("Quantity is greater than available quantity")
                self.items[product]+=product.quantity
            else:
                if product.quantity>product.quantity:
                    raise ValueError("Quantity is greater than available quantity")
                self.items[product] = product.quantity
            

    def display(self):
        result  = []
        for item in self.items.items():
            result.append({'Product Id':item[0].product_id,'Product Name':item[0].name,'Product Price':item[0].price,'Cart Quantity':item[1]})
        return result
                    
    def total_amount(self):

            for price in self.items.keys():
                    self.sum+=price.price*self.items[price]
            if self.sum == 0:
                raise ValueError("Cart Value is 0. Please add products to the cart")
            return self.sum
        
    def display_order(self):
        print("--------------------ORDER DETAILS----------------------")
        print(f"Order Id: {self.order_id}\nCustomer Name: {self.customer.name}\nStatus: {self.status}")
        print("Items")
        print(self.display())
        print(f"Total Amount: {self.total_amount()}")
        return "------------------------------"
    
    def confirm_order(self):
        self.status = "Confirmed"
        print("order confirmed")
        
    def cancel_order(self):
        self.status = "Cancelled"  
        print("order cancelled")

class OrderItem:
   
    quantity = PositiveNumber()
    def   __init__(self,product,quantity):
        self.price = product.price
        self.id = product.product_id
        self.name = product.name
        self.quantity = quantity
        
    def subtotal(self):
        return self.quantity*self.product.price
 
