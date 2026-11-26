# 🛒 E-Commerce Management System

A console-based E-Commerce Management System developed using **Python, Object-Oriented Programming (OOP), and SQLite**.

This project simulates the core operations of an e-commerce application, including product management, customer registration, shopping carts, order processing, payments, inventory management, and order cancellation.

## 🚀 Features

### 1. Product Management
- Add new products.
- View available products.
- Update product stock.
- Delete products.
- Validate product prices and quantities.

### 2. Customer Management
- Register new customers.
- View registered customers.
- Update customer information.
- Delete customer records.
- Validate email addresses and phone numbers.

### 3. Shopping Cart
- Add products to the cart.
- Remove products from the cart.
- Update product quantities.
- Calculate cart totals.
- Validate product availability and stock.

### 4. Order Management
- Create orders from shopping carts.
- Support multiple products in a single order.
- Maintain individual order items.
- Preserve product prices at purchase time.
- Track order status.
- Retrieve order information and history.

### 5. Payment Management
- UPI payment.
- Card payment.
- Cash payment.
- Payment success and failure handling.

### 6. Inventory Management
- Automatically reduce stock after successful payment.
- Prevent negative stock.
- Restore stock when confirmed orders are cancelled.

### 7. Database Management
- SQLite database integration.
- CRUD operations.
- Primary and foreign key relationships.
- Database transactions.
- Rollback support for failed operations.

### 8. Command-Line Interface
- Interactive terminal menu.
- Product and customer registration.
- Cart and checkout operations.
- Payment processing.
- Order management.

## 🧠 Object-Oriented Programming Concepts

This project demonstrates practical applications of Python OOP concepts:

| Concept | Application |
|---|---|
| Classes and Objects | Product, Customer, Order, Payment |
| Encapsulation | Data validation and controlled attribute access |
| Inheritance | Different payment method classes |
| Polymorphism | Different implementations of `pay()` |
| Abstraction | Abstract Payment class |
| Properties | Validated attributes |
| Descriptors | Custom attribute validation |
| Dunder Methods | Custom object behaviour |
| Composition | Order and OrderItem relationships |
| Context Managers | Database resource management |
| Exception Handling | Handling invalid operations and database errors |

## 🏗️ System Architecture

The application uses separate classes for business entities, database operations, and application coordination.

```text
EcommerceApp
    |
    |---- Product
    |---- Customer
    |---- ShoppingCart
    |---- Order
    |       |
    |       |---- OrderItem
    |
    |---- Payment
    |       |
    |       |---- UPIPayment
    |       |---- CardPayment
    |       |---- CashPayment
    |
    |---- Database
            |
            |---- SQLite
```

## 🗄️ Database Design

The application uses SQLite for persistent data storage.

Main database tables:

- `products` – Stores product details and available stock.
- `customers` – Stores customer information.
- `orders` – Stores order details and status.
- `order_items` – Stores individual products belonging to each order.

### Database Relationships

- One customer can have multiple orders.
- One order can contain multiple order items.
- One product can appear in multiple order items.

## ⚙️ Technologies Used

- **Programming Language:** Python
- **Database:** SQLite
- **Database Library:** Python `sqlite3`
- **Interface:** Command-Line Interface (CLI)
- **Programming Paradigm:** Object-Oriented Programming

## 📥 Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git

SQLite support is included in Python through the built-in `sqlite3` module.

### 1. Clone the repository

```bash
git clone https://github.com/Kartik-curl/terminal-oop-based-ecommerce.git
```

### 2. Navigate to the project directory

```bash
cd ecommerce
```

### 3. Run the application

```bash
python main.py
```

If your entry-point file has a different name, replace `main.py` with that filename.

The SQLite database will be created automatically if your application is configured to create it on startup.

## ▶️ Application Workflow

```text
Start Application
       |
       v
Display Main Menu
       |
       v
Product / Customer Management
       |
       v
Add Products to Shopping Cart
       |
       v
Validate Cart
       |
       v
Create Order
       |
       v
Save Order and Order Items
       |
       v
Process Payment
       |
       v
Update Order Status
       |
       v
Update Product Inventory
       |
       v
Complete Transaction
```

## 🔒 Data Integrity

The project uses SQLite transactions to maintain consistency during important operations.

For example, when saving an order with multiple order items, if an item insertion fails, the transaction can roll back the entire operation.

Foreign keys help maintain relationships between customers, orders, products, and order items.

## 📚 Learning Objectives

The primary objective of this project is to apply Python OOP concepts in a practical application rather than just learning them theoretically.

It also provides experience with:

- Designing class relationships.
- Building reusable methods.
- Separating business logic from database operations.
- Working with relational databases.
- Implementing transaction-safe operations.
- Developing a complete console-based application.

## 🔮 Future Improvements

- Graphical user interface or web frontend.
- REST API integration using FastAPI.
- Secure authentication and authorization.
- Integration with a real payment gateway.
- Automated unit and integration tests.
- Sales reports and analytics.
- Product search and filtering.

## 👨‍💻 Author

**Kartik**

- GitHub: [@kartik-curl](https://github.com/kartik-curl)

---

⭐ If you find this project useful for learning Python OOP, consider giving the repository a star.