class Student:
    def __init__(self, name, roll_num, physics_marks, math_marks, english_marks):
        self.name = name
        self.roll_num = roll_num
        self.physics_marks = physics_marks
        self.math_marks = math_marks
        self.english_marks = english_marks

    def total_marks(self):
        return self.physics_marks + self.math_marks + self.english_marks

    def calculate_percentage(self):
        percentage = self.total_marks() / 300 * 100
        return percentage

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A"
        elif percentage >= 75:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 50:
            return "D"
        elif percentage < 50:
            return "E"
        else:
            return "Fail"

    def complete_result(self):
        print("\nCOMPLETE RESULT")
        print("Student Name : ", self.name)
        print("Student Roll Num : ", self.roll_num)
        print("\n--- Subject Marks ---")
        print("Physics Marks : ", self.physics_marks)
        print("Math Marks : ", self.math_marks)
        print("English Marks : ", self.english_marks)
        print("\nPercentage : ", self.calculate_percentage())
        print("Grade : ", self.calculate_grade())

stud1 = Student("Mayank", 101, 85, 60, 93)
stud2 = Student("Madhav", 102, 70, 92, 83)
stud3 = Student("Lalit", 103, 60, 75, 87)

while True:
    print("\n=== STUDENT RESULT SYSTEM ===")
    print("\n1. Mayank's Result")
    print("2. Madhav's Result")
    print("3. Lalit's Result")
    print("4. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Mayank's Result")

        print("Total Marks Out of 300 : ", stud1.total_marks())
        print("Percentage : ", stud1.calculate_percentage())
        print("Grade : ", stud1.calculate_grade())
        stud1.complete_result()

    elif choice == 2:
        print("Madhav's Result")
        print("Total Marks Out of 300 : ", stud2.total_marks())
        print("Percentage : ", stud2.calculate_percentage())
        print("Grade : ", stud2.calculate_grade())
        stud2.complete_result()

    elif choice == 3:
        print("Lalit's Result")
        print("Total Marks Out of 300 :  ", stud3.total_marks())
        print("Percentage : ", stud3.calculate_percentage())
        print("Grade : ", stud3.calculate_grade())
        stud3.complete_result()

    elif choice == 4:
        print("Thank you for using this program")
        break

    else:
        print("Invalid Choice")