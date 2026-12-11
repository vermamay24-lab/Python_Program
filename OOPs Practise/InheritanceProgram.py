#Create a Python program using inheritance with the following requirements:

"""
* Create a parent class Vehicle.
* Add a method start() inside Vehicle that prints "Vehicle is starting".
* Create a child class Car that inherits from Vehicle.
* Add a method drive() inside Car that prints "Car is driving".
* Create an object of Car.
* Use that object to call both start() and drive().
"""

'''
class Vehicle:
    def start(self):
        print("Vehicle is Starting")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

c = Car()
c.start()
c.drive()
'''

# Create a parent class Person with an __init__() method that accepts name and stores it.

#Create a child class Student that inherits from Person. Its __init__() should accept name and course, and initialize both values.

'''
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course

s = Student('Mayank', 'Python')
print("Name : ", s.name)
print("Course : ", s.course)
'''

# Real-Time Scenario: Employee Management System

'''
class Employee:
    def __init__(self, name, salary):
        self.name = name 
        self.salary = salary

    def work(self):
        print(f"{self.name} is working as an employee.")

class Developer(Employee):
    def work(self):
        print(f"{self.name} is developing software")

d = Developer('Mayank', '25000')
d.work()
'''

# Smart Employee System

'''
class TechnicalSkills:
    def write_code(self):
        print("Writing a Python code")

class ManagementSkills:
    def manage_team(self):
        print("Managing development team")

class Techlead(TechnicalSkills, ManagementSkills):
    pass

t = Techlead()
t.write_code()
t.manage_team()
'''

## E-Commerce System

'''
class User:
    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} logged in")

class Customer(User):
    def place_order(self):
        print(f"{self.name} placed your order")

class PremiumCustomer(Customer):
    def get_discount(self):
        print(f"{self.name} gets 20% discount")

pc = PremiumCustomer("Mayank")
pc.login()
pc.place_order()
pc.get_discount()
'''

## Notification System

'''
class Notification:
    def send(self):
        print("Sending Notification")

class EmailNotification(Notification):
    def send(self):
        print('Sending Email Notifications')

class SMSNotification(Notification):
    def send(self):
        print("Send SMS Notifications")

e = EmailNotification()
e.send()
s = SMSNotification()
s.send()
'''

## Payment System

'''
class Payment:
    def process_payment(self):
        print("processing Payment")

class CardPayment(Payment):
    def process_payment(self):
        print("Processing card payment")

class UPIPayment(Payment):
    def process_payment(self):
        print("Processing UPI payment")

c = CardPayment()
c.process_payment()
u = UPIPayment()
u.process_payment()
'''

## food delivery application

'''
class MainClass:
    def __init__(self, name):
        self.name = name

    def login(self):
            print(f"{self.name} logged in")

class Customer(MainClass):

    def place_order(self):
        super().login()
        print(f"{self.name} placed an order")

class Delivery_Partner(MainClass):

    def accept_delivery(self):
        super().login()
        print(f"{self.name} accepted a delivery")

c = Customer("Mayank")
c.place_order()
print()
d = Delivery_Partner("Madhav")
d.accept_delivery()
'''