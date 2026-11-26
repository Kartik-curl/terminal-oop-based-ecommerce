from abc import ABC,abstractmethod


class PositiveNumber:
    def __set_name__(self,owner,name):
        self.name   ='_'+str(name)
        
    def __get__(self, instance, owner):
        return getattr(instance,self.name)
        
    def __set__(self, instance, value):
        if value<  0:
            raise ValueError("Price can't be negative")
        setattr(instance,self.name,value)
             
class Payment(ABC):
    @abstractmethod
    def pay(self,order):
        pass    
    
class UPIPayment(Payment):
    
    amount = PositiveNumber()
    def __init__(self,upi_id):
        self.upi_id = upi_id
    def pay(self, order):
        print("Processing UPI Payment")
        print(f"UPI ID : {self.upi_id}")
        print(f"Amount : {order.total_amount()}")
        print("Payment Successful")
        return True
        
 
class CardPayment(Payment):
    amount = PositiveNumber()
    
    def __init__(self,card_no):
        self.card_no = card_no
    def pay(self, order):
        print("Processing Card Payment")
        print(f"Card NO: {self.card_no}")
        print(f"Amount : {order.total_amount()}")
        print("Payment Successful")
        return True
       