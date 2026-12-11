## Question 1 — Bank Account System 🏦

class BankAccount:
    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance

    def deposit(self):
        amount = int(input("Enter amount to deposit: "))
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully")
        else:
            print("Amount must be positive")

    def withdraw(self):
        amount = int(input("Enter amount to withdraw: "))
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient funds")

    def balance_enquiry(self):
        print("Balance is : ", self.balance)

    def display_details(self):
        print("Name:", self.name)
        print("Account No:", self.acc_no)
        print("Balance:", self.balance)

bas = BankAccount("Mayank", 990410110004328, 5000)
bas1 = BankAccount("Madhav", 990410110004329, 10000)

while True:

    print("WELCOME TO THE BANK ACCOUNT SYSTEM")
    print("1. Mayank's ACCOUNT ")
    print("2. Madhav's ACCOUNT")
    print("3. EXIT")

    choice = input("Enter your choice: ")
    if choice == "1":

        print("1. BANK ACCOUNT DEPOSIT")
        print("2. BANK ACCOUNT WITHDRAW")
        print("3. BALANCE ENQUIRY ")
        print("4. SHOW ACCOUNT DETAILS")
        print("5. EXIT")

        while True:
            choice = input("Enter your choice: ")
            if choice == "1":
                bas.deposit()
            elif choice == "2":
                bas.withdraw()
            elif choice == "3":
                bas.balance_enquiry()
            elif choice == "4":
                bas.display_details()
            elif choice == "5":
                break
            else:
                print("Invalid choice")

    elif choice == "2":

        print("1. BANK ACCOUNT DEPOSIT")
        print("2. BANK ACCOUNT WITHDRAW")
        print("3. BALANCE ENQUIRY ")
        print("4. SHOW ACCOUNT DETAILS")
        print("5. EXIT")

        while True:
            choice = input("Enter your choice: ")
            if choice == "1":
                bas1.deposit()
            elif choice == "2":
                bas1.withdraw()
            elif choice == "3":
                bas1.balance_enquiry()
            elif choice == "4":
                bas1.display_details()
            elif choice == "5":
                break
            else:
                print("Invalid choice")

    elif choice == "3":
        print("Thank you for using this program")
        break

    else:
        print("Invalid choice")

















