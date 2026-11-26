class Cart:
    def __init__(self,customer):
        self.customer = customer
        self.items = {}
        self.sum= 0
        
    def validate_cart(self):
        if not self.items:
            raise ValueError("Cart is empty")
        for product,quantity in self.items.items():
            if quantity<=0:
                raise ValueError("Invalid Quantity")
            if quantity>product.quantity:
                raise ValueError('Insufficient Stock')
            print(product,quantity)
            return True
        
    def add_product(self,product,quantity):
        if product in self.items.keys():
            if quantity+self.items[product]>product.quantity:
                raise ValueError("Quantity is greater than available quantity")
            self.items[product]+=quantity
            print("Product added to the cart successfully")
            
        else:
            if quantity>product.quantity:
                raise ValueError("Quantity is greater than available quantity")
            self.items[product] = quantity
            print("Product added to the cart successfully")
           
            
    def remove_product(self,product):
        if product in self.items.keys():
             self.items.pop(product)
        else:
            print("Product not found in the cart")
            
    def update_quantity(self,product,quantity):
        if product in self.items.keys():
            if quantity+self.items[product]>product.quantity:
                    raise ValueError("Quantity is greater than available quantity")
            else:
                self.items[product]+=quantity
        else:
            raise ValueError("Item not found in the cart")
                
    def total_price(self):
       
        for price in self.items.keys():
                self.sum+=price.price*self.items[price]
        if self.sum == 0:
            raise ValueError("Cart Value is 0. Please add products to the cart")
        return self.sum

    def display(self):
        result  = []
        for item in self.items.items():
            result.append({'Product Id':item[0].product_id,'Product Name':item[0].name,'Product Price':item[0].price,'Cart Quantity':item[1]})
        if result:
            print(result)
        else:
            print("Empty Cart")
            
           