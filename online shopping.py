# Online Shopping Order Management System

import threading

# Create Order class
class Order:
    def __init__(self, oid, product, quantity, stock):
        self.oid = oid
        self.product = product
        self.quantity = quantity
        self.stock = stock
        self.order_placed = False

    # Place order method
    def place_order(self):
        print("\n--- Order Processing ---")

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero!")

        if self.quantity > self.stock:
            raise ValueError("Ordered quantity exceeds available stock!")

        print("Order placed successfully!")
        self.order_placed = True

    # Update stock method
    def update_stock(self):
        if self.order_placed:
            self.stock = self.stock - self.quantity
            print("Stock updated successfully!")

    # Display order details
    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


try:
    # Accept order details
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID! Enter numeric ID.")

    product = input("Enter Product Name: ")

    if product.strip() == "":
        raise ValueError("Product name cannot be empty!")

    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    if stock < 0:
        raise ValueError("Stock cannot be negative!")

    # Create order object
    order = Order(oid, product, quantity, stock)

    # Create order processing thread
    def process_order():
        order.place_order()

    # Create stock update thread
    def stock_update():
        order.update_stock()

    t1 = threading.Thread(target=process_order)
    t2 = threading.Thread(target=stock_update)

    # Start order processing first
    t1.start()
    t1.join()

    # Update stock after order processing
    t2.start()
    t2.join()

    # Display final order details
    order.display_order()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
