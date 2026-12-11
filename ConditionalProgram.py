#Write a Python program to check if a given number is positive or negative, or zero.
'''
n = int(input("Enter any number : "))

if n == 0:
    print("Zero")
elif n > 0:
    print("Positive Number")
else:
    print("Negative Number")
'''

# Write a Python program to find the largest of given Two numbers.
'''
n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))

if n1 > n2:
    print(f"{n1} is largest number")
else:
    print(f"{n2} is largest number")
'''

# Write a Python program to find the largest of given Three numbers.
'''
n1 = int(input("Enter first number : "))
n2 = int(input("Enter second number : "))
n3 = int(input("Enter third number : "))

if n1 > n2 and n1 > n3:
    print(f"{n1} is largest number")
elif n2 > n3:
    print(f"{n2} is largest number")
else:
    print(f"{n3} is largest number")
'''

# Write a Python program to check if a given number is even or odd.  
'''
n = int(input("Enter any number : "))

if n % 2 == 0:
    print(f"{n} is Even Number")
else:
    print(f"{n} is Odd Number")
'''

# Write a Python program to determine the grade of a student based
# on their marks. 
'''
marks = int(input("Enter marks : "))

if marks >= 90:
    print("A+ Grade")
elif marks >= 60:
    print("A Grade")
elif marks >= 50:
    print("B Grade")
elif marks >= 35:
    print("C Grade")
else:
    print("Fail")
'''

# Write a program to check given number is divisible by 5 or not? 
'''
n = int(input("Enter any number : "))

if n % 5 == 0:
    print(f"{n} is a Divisible by 5")
else:
    print(f"{n} is a not Divisible by 5")
'''

# Write a program to check whether the given Person is eligible
# for Vote or not?
'''
age = int(input("Enter age : "))

if age >= 18:
    print("Eligible for vote")
else:
    print("Not Eligible for vote")
'''

# Write a Python program to check whether a given
# number is prime or not. 
'''
n = int(input("Enter any number : "))

if n <= 1:
    print(f"{n} is not prime number")
elif n == 2:
    print(f"{n} is prime number")
elif n % 2 ==0:
    print(f"{n} is not prime number")
else:
    print(f"{n} is prime number")
'''

# Write a Python program to check if a year is a leap year or not. 
'''
year = int(input("Enter Year : "))

if year % 400 == 0:
    print(f"{year} is leap year")
elif year % 4 == 0 and year % 100 != 0:
    print(f"{year} is leap year")
else:
    print(f"{year} is not leap year")
'''


# Check some indentation rules
"""
if 10 > 5:
    print("Line 1")
    print("Line 2")
    print("Line 3")
    print("Line 4")
    print("Line 5")
"""








