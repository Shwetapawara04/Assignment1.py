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
        print("\n===== ORDER PROCESSING =====")

        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero!")

        if self.quantity > self.stock:
            raise ValueError("Ordered quantity exceeds available stock!")

        self.order_placed = True
        print("Order placed successfully!")

    # Update stock method
    def update_stock(self):
        if self.order_placed:
            self.stock = self.stock - self.quantity
            print("Stock updated successfully!")
        else:
            print("Stock not updated because order was not placed.")

    # Display order details
    def display_order(self):
        print("\n===== ORDER DETAILS =====")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Ordered Quantity:", self.quantity)
        print("Remaining Stock:", self.stock)

        if self.order_placed:
            print("Order Status: Confirmed")
        else:
            print("Order Status: Failed")


try:
    print("===== WELCOME TO ONLINE SHOPPING =====")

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
        raise ValueError("Available stock cannot be negative!")

    # Create order object
    order = Order(oid, product, quantity, stock)

    # Order processing thread function
    def process_order():
        try:
            order.place_order()
        except ValueError as e:
            print("Order Error:", e)

    # Stock update thread function
    def update_stock():
        order.update_stock()

    # Create two threads
    t1 = threading.Thread(target=process_order)
    t2 = threading.Thread(target=update_stock)

    # Start order processing thread
    t1.start()
    t1.join()

    # Start stock update thread after order processing
    t2.start()
    t2.join()

    # Display final order details
    order.display_order()

    print("\nThank you for shopping!")

except ValueError as e:
    print("Input Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
