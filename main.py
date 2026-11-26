

from cust import Customer
from database.database import Database
from cart import Cart
from payment import CardPayment, UPIPayment
from order import Order,OrderItem
from Product import Product
from numpy import double



        

class EcommerceApp:
    def __init__(self,database):
        
        self.database= database
        self.customer = None
        self.cart = Cart(self.customer)
        self.order = None
        
    def run(self):
    
        while True:
            
            print("1. Add Product")
            print("2.  Register Customer")
            print("3. View Products")
            print("4. View Customers")
            print("5. Add Product to Cart")
            print("6. View Cart")
            print("7. Checkout")
            print("8. Make Payment")
            print("9. Cancel Order")
            print("10. Press any key to exit")
            flag = int(input("Enter your choice: "))
          
            if flag == 1:
                self.add_product()
            elif flag == 2:
                self.add_customer()
            elif flag == 3:
                self.view_products()
            elif flag == 4:
                self.view_customers()
                
            elif flag == 5:
                if self.customer:
                    self.add_to_cart()
                else:
                    self.customer_verify()
            elif flag == 6:
                self.view_cart()
            elif flag ==7:
                if self.customer:
                    self.checkout()
                else:
                    self.customer_verify()
            elif flag == 8:
                if self.customer:
                    self.payment_process()
                else: 
                    self.customer_verify()
            elif flag == 9:
                if self.customer:
                    self.cancel_order()
                else:
                    self.customer_verify()
            else:
                break
    def customer_verify(self):
        print("Please enter customer id to continue")
        id = int(input("Enter the id of the customer: "))
        with Database(self.database) as db:
            db.cursor.execute(f"""SELECT * FROM CUSTOMERS WHERE id ={id} """)
            data = db.cursor.fetchone()
            if data:
                self.customer = Customer(data[0],data[1],data[2],data[3])
            else:
                print("NO customer with this id exists")    
    def add_customer(self):
        customer_id = input("Enter customer id: ")
        name= input("Enter customer name: ")
        email = input("Enter customer Email: ")
        number = double(input("Enter customer Number: "))
        self.customer = Customer(customer_id,name,email,number)
        with Database(self.database) as db:
            db.create_tables()
            db.add_customer(self.customer)
        
                
    def add_product(self):
            product_id = input("Enter product id: ")
            name= input("Enter product name: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            product = Product(product_id,name,price,quantity)
            with Database(self.database) as db:
                db.create_tables()
                db.add_product(product)
    
    def view_products(self):
        with Database(self.database) as db:
            print(db.get_products())
        
    def view_customers(self):
        with Database(self.database) as db:
            print(db.get_customers())
    
    def add_to_cart(self):
        product_id = input("Enter the product id : ")
        with Database(self.database) as db:
            db.cursor.execute(f"SELECT * FROM PRODUCTS WHERE id = {product_id} ")
            data = db.cursor.fetchone()
            
        if data:
            product= Product(data[0],data[1],data[2],data[3])
            quantity = int(input("Enter the quantity: "))
            self.cart.add_product(product,quantity)
        else:
            print("NO such product with this id exists")
        
    def view_cart(self):
        self.cart.display()
        
    
    def checkout(self):
        self.order = Order(self.customer)
        self.cart.validate_cart()
        
        for item in self.cart.items:
            print(self.cart.items)
            product = OrderItem(item,self.cart.items[item])
            self.order.add_product(product)
        
        with Database(self.database) as db:
            print(self.order.customer)
            db.add_order(self.order)
            db.add_order_items(self.order)
        
        return self.order
    
    
    def payment_process(self):
        print("1. UPI Payment")
        print("2. Card Payment")
        pay = int(input("Enter payment method: "))
        if pay == 1:
            upi = input("Enter UPi id : ")
            payment = UPIPayment(upi)
            payment.pay(self.order)
        elif pay == 2:
            card_no = input("Enter Card Number:")
            payment = CardPayment(card_no)
            payment.pay(self.order)
        else:
            print("Unsupported payment method")
            
    def cancel_order(self):
        self.order.cancel_order()


app = EcommerceApp("ecommerce/ecommerce.db")
app.run()

