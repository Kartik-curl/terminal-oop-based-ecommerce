
             
class Customer:

    def __init__(self,customer_id,name,email,number):
        self.customer_id = customer_id
        self.name  = name
        self._email = email
        self.number = number
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self,value):
        if '@' not in value:
            raise ValueError("Email should contain @")
        self._email = value
    
    
    def display_info(self):
        print(f"Customer Id: {self.customer_id}\nName : {self.name}\nEmail: {self.email}\nPhone Number: {self.number}")
        
        