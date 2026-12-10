# Movie Ticket Booking System

try:
    print("===== WELCOME TO MOVIE TICKET BOOKING =====")

    # Accept customer details
    name = input("Enter Customer Name: ")

    if name.strip() == "":
        raise ValueError("Customer name cannot be empty!")

    tickets = int(input("Enter Number of Tickets: "))

    if tickets <= 0:
        raise ValueError("Tickets must be greater than zero!")

    price = float(input("Enter Ticket Price: "))

    if price <= 0:
        raise ValueError("Ticket price must be greater than zero!")

    # Calculate total cost
    total = tickets * price

    # Display booking receipt
    print("\n========== BOOKING RECEIPT ==========")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price: Rs.", price)
    print("Total Amount: Rs.", total)
    print("Booking Status: Confirmed")
    print("Thank you for booking!")

except ValueError as e:
    print("Input Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
