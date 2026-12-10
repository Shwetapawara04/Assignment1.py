# Hospital Patient Management System

import threading

# Create Patient class
class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    # Registration thread function
    def registration(self):
        print("\n--- Patient Registration ---")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    # Consultation thread function
    def consultation(self):
        print("\n--- Consultation Details ---")
        print("Patient", self.name, "is under consultation.")
        print("Consultation Status: Completed")


try:
    # Accept patient details
    pid = input("Enter Patient ID: ")

    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric!")

    name = input("Enter Patient Name: ")

    if name.strip() == "":
        raise ValueError("Patient name cannot be empty!")

    disease = input("Enter Disease Name: ")

    if disease.strip() == "":
        raise ValueError("Disease name cannot be empty!")

    # Create patient object
    p = Patient(pid, name, disease)

    # Create two threads
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    # Start threads
    t1.start()
    t2.start()

    # Wait for both threads
    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
