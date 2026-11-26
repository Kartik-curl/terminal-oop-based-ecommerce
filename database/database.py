import sqlite3
class Database:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        self.cursor.close()
        self.conn.close()
        return False

    def __init__(self,db_name):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.cursor = self.conn.cursor()
    
    def close(self):
        self.cursor.close()
        self.conn.close()
        
    def create_table_products(self):
        self.cursor.execute(f"""CREATE TABLE IF  NOT EXISTS products(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        price REAL NOT NULL,
        quantity INTEGER NOT NULL
        )  """)
    def create_table_customers(self):
         self.cursor.execute(f"""CREATE TABLE IF  NOT EXISTS customers(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                number BIGINT NOT NULL
                )  """)
    def create_table_order(self):
         self.cursor.execute(f"""CREATE TABLE IF  NOT EXISTS orders(
                        id INTEGER PRIMARY KEY,
                        customer_id INTEGER,
                        total REAL,
                        status TEXT,
                        FOREIGN KEY(customer_id) REFERENCES customers(id)
                        )
                        """)
    def create_table_order_items(self):
         self.cursor.execute(f"""CREATE TABLE IF  NOT EXISTS order_items(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL UNIQUE,
                                order_id INTEGER,
                                unit_price REAL NOT NULL,
                                quantity INTEGER NOT NULL,
                                FOREIGN KEY (name) REFERENCES   products(name),
                                FOREIGN KEY (order_id) REFERENCES orders(id)
                                )
                                """)
    def create_tables(self):
        self.create_table_customers()
        self.create_table_order()
        self.create_table_products()
        self.create_table_order_items()
        self.conn.commit()
    
    
    def add_product(self,product):
        self.cursor.execute("""INSERT INTO products(id,name,price,quantity) VALUES( ? ,? ,?, ?)
                            
                            """,(product.product_id,product.name,product.price,product.quantity))
        self.conn.commit()
       
        print("Product Added Successfully")
    
    def get_products(self):
        try:
            self.cursor.execute("""SELECT * FROM PRODUCTS""")
            rows = self.cursor.fetchall()
            coloums = ['id','name','price','quantity']
            result =[]
            if not rows:
                return []
            for row in rows:
                product = dict(zip(coloums,row))
                result.append(product)
            return result
        except sqlite3.Error as e:
             print(f"Error occured: {e}")
             return []
         
    def update_product(self,product_id,new_quantity):
        if new_quantity<0:
            raise ValueError("New Quantity can't be less than 0")
        try: 
            self.cursor.execute(f"SELECT * FROM products WHERE id = {product_id}")
            found = self.cursor.fetchall()
            if found:
                self.cursor.execute(f"""UPDATE products SET quantity = ? where id = ?""",(new_quantity,product_id))
                self.conn.commit()
                return "Record Updated Successfully"
            return "Record Not Found"
        except sqlite3.Error as e:
                self.conn.rollback()
                print(f"Error occured: {e}")
    
    def delete_product(self,product_id):
        try:
            self.cursor.execute(f"SELECT * FROM products WHERE id = {product_id}")
            found = self.cursor.fetchall()
            if found:
                self.cursor.execute(f"""DELETE FROM products where id = {product_id}""")    
                self.conn.commit()
                return "Record Deleted Successfully"
            return "Record Not Found"
        except sqlite3.Error as e :
            self.conn.rollback()
            print(f"Error : {e}") 
            
            
    def add_customer(self,customer):
        self.cursor.execute("""INSERT INTO customers(id,name,email,number) VALUES( ? ,? ,?, ?)
                                    """,(customer.customer_id,customer.name,customer.email,customer.number))
        self.conn.commit()
        print("Customer Added Successfully")     
    
    def get_customers(self):
        try:
            self.cursor.execute("""SELECT * FROM customers""")
            rows = self.cursor.fetchall()
            coloums = ['id','name','email','number']
            result =[]
            if not rows:
                        return []
            for row in rows:
                product = dict(zip(coloums,row))
                result.append(product)
            return result
        except sqlite3.Error as e:
                print(f"Error occured: {e}")
                return []
    
    def delete_customers(self,customer_id):
        try: 
            self.cursor.execute(f"""SELECT * FROM customers WHERE id = {customer_id}""")    
            res = self.cursor.fetchall()
            if not res:
                return "Customer Not Found"
            self.cursor.execute(f"DELETE FROM customers WHERE id ={customer_id}")
            self.conn.commit()
            print("Customer Deleted Successfully")
        except sqlite3.Error as e:
            print(f"Errro : {e}")
            self.conn.rollback()
    
    def add_order(self,order):
        self.cursor.execute("""INSERT INTO orders(id,customer_id,total,status) VALUES(? , ? , ? , ?)""",(order.order_id,order.customer.customer_id,order.sum,order.status))
        self.conn.commit()
        print("Order added Successfully")
    
    def update_order_status(self,order):
        try:
            self.cursor.execute(f"""SELECT * FROM orders WHERE id = {order.order_id}""")
            result = self.cursor.fetchall()
            if result:
                self.cursor.execute(f"""UPDATE orders SET status = 'Confirmed' WHERE id = {order.order_id}""")
                self.conn.commit()
        except sqlite3.Error as e:
            print(f"Errro : {e}")
            
    def get_order_by_id(self,order_id):
        try :
            self.cursor.execute(f"""SELECT * FROM orders where id = {order_id}""")
            res= self.cursor.fetchall()
            if res:
                return res
            print("Order not found")
        except sqlite3.Error as e:
                    self.conn.rollback()
                    print(f"Error :{e}")
    
    def add_order_items(self,order):
        try:
            
            for item in order.items:
                
                self.cursor.execute("""INSERT INTO order_items(name,order_id,unit_price,quantity) VALUES(?,?,?,?)""",(item.name,order.order_id,item.price,order.items[item]))
                self.conn.commit()
            print("Added successfullly")
        except sqlite3.Error as e:
            self.conn.rollback()
            print(f"Error :{e}")
    def reduce_stock_for_order(self,order):
        with self.conn:
            for item in order.items:
                quantity = order.items[item]
                id = item.product_id
                self.cursor.execute(
                        f"""UPDATE products SET quantity = quantity -? WHERE id = ? and quantity >= ?"""
                ,{quantity,id,quantity})        
        return True
    