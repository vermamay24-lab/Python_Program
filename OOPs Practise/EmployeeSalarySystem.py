
class Employee:
    def __init__(self, emp_name, employee_id, basic_salary, performance):
        self.emp_name = emp_name
        self.employee_id = employee_id
        self.basic_salary = basic_salary
        self.performance = performance

    def calculate_bonus(self):
        if self.performance.lower() == "excellent":
            bonus =  self.basic_salary * 0.20
            return bonus

        elif self.performance.lower() == "good":
            bonus =  self.basic_salary * 0.10
            return bonus

        elif self.performance.lower() == "average":
            bonus =  self.basic_salary * 0.05
            return bonus

        elif self.performance.lower() == "poor":
            bonus =  0
            return bonus

        else:
            raise ValueError("Invalid Performance")

    def calculate_final_salary(self):
        final_salary = self.basic_salary + self.calculate_bonus()
        return final_salary

    def display_details(self):
        print("Employee Name : ", self.emp_name)
        print("Employee ID : ", self.employee_id)
        print("Basic Salary : ", self.basic_salary)
        print("Performance : ", self.performance)

emp1 = Employee("Mayank", 101, 30000, "Excellent")
emp2 = Employee("Madhav", 102, 25000, "Good")
emp3 = Employee("Lalit", 103, 35000, "Average")

while True:
    print("\nEmployee Salary System")
    print("1. Mayank's Details")
    print("2. Madhav's Details")
    print("3. Lalit's Details")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\nMayank's Details")
        emp1.display_details()
        print("Monthly Bonus : ", emp1.calculate_bonus())
        print("Final Salary : ", emp1.calculate_final_salary())

    elif choice == 2:
        print("\nMadhav's Details")
        emp2.display_details()
        print("Monthly Bonus : ", emp2.calculate_bonus())
        print("Final Salary : ", emp2.calculate_final_salary())

    elif choice == 3:
        print("\nLalit's Details")
        emp3.display_details()
        print("Monthly Bonus : ", emp3.calculate_bonus())
        print("Final Salary : ", emp3.calculate_final_salary())

    elif choice == 4:
        print("Thank you for using this program")
        break

    else:
        print("Invalid Choice")
