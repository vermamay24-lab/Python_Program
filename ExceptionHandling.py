# 1.Handle the case when the user enters 0 as the denominator using try...except.

'''
try:
    n1 = int    (input("Enter first number : "))
    n2 = int(input("Enter second number : "))

    if n2 == 0:
        raise ZeroDivisionError("Cannot Divide by Zero")
    
    result = n1 / n2

except ZeroDivisionError as e:
    print(f"Error : {e}")

else:
    print(f"Result : {result}")

finally:
    print("Program Completed!")
'''

# 2.Handle invalid input like 'abc' gracefully using ValueError.

'''
try:
    n1 = int(input("Enter first number : "))
    n2 = int(input("Enter second number : "))
    
    if n2 == 0:
        raise ZeroDivisionError("Cannot Divide by Zero")

    result = n1/n2
except ValueError as e:
    print("Error : ", e)
    
except ZeroDivisionError as e:
    print(f"Error : {e}")

else:
    print(f"Result : {result}")

finally:
    print("Program Completed!")
'''

# 3.Handle the case when the file does not exist using FileNotFoundError.

'''
import os

filename = 'demo1.txt'

try:
    if not os.path.exists(filename):
        raise FileNotFoundError("File not found")
    
    with open(filename, 'r') as file:
        data = file.read()

except FileNotFoundError as e:
    print("Error : ", e)

else:
    print(f"File Data : {data}")

finally:
    print("Program completed!")
'''

# 4.Handle the case when the index is out of range.

'''
lst = [10,20,30,40,50]

try:
    index = int(input("Enter Index number : "))
    if index in range(len(lst)):
        result = lst[index]
    else:
        raise IndexError("Enter valid Index number")
except IndexError as e:
    print("Error : ", e)

except ValueError as e:
    print("Error : ", e)

else:
    print(f"Value of that Index {index} is : {result}")

finally:
    print("List Operation Completed!")
'''

# 5.Handle the error when input is negative (using math.sqrt) using ValueError.

'''
import math

try:
    n = int(input("Enter any number : "))

    if n < 0:
        raise ValueError("Enter Valid Number")

    result = math.sqrt(n)
        
except ValueError as e:
    print("Error : ", e)

else:
    print("Result : ", result)

finally:
    print("Program Completed!")
'''

# 6.Handle the case when the key does not exist.

'''
student = {'id' : 101, 'name' : 'Mayank'}


user = input("Enter Key to get value : ")

try:
    if user not in student:
        raise KeyError("Key not found")
    val = student[user]

except KeyError as e:
    print("Error : ", e)

else:
    print("Value is : ", val)

finally:
    print("Program completed!")
'''

# 7.Raise and handle a custom exception if the user's guess is incorrect..

'''
class InvalidGuess(Exception):
    pass

target = 50
count = 5

while True:
    if count == 0:
        print("Better luck Next Time!")
        break
    else:
        try:
            n = int(input("Enter number : "))

            if n > target:
                count -= 1
                raise InvalidGuess("Number is too big!")

            elif n < target:
                count -= 1
                raise InvalidGuess("Number is too small!")
            
            else:
                result = "Congratulations! Your Guess is correct."

        except InvalidGuess as e:
            print(e)

        except ValueError as e:
            print("Error : ", e)

        else:
            print(result)
            break

        finally:
            print("Remaining Attempt : ", count)
'''

# 8.Raise and handle a custom exception if credentials are incorrect.

'''
class InvalidCredentialsError(Exception):
    pass

username = 'Mayank'
password = '7828'

try:
    user_name = input("Enter User Name : ")
    pass_word = input("Enter Password : ")

    if user_name != username:
        raise InvalidCredentialsError("Username is Incorrect! ")
    if pass_word != password:
        raise InvalidCredentialsError("Password is Incorrect! ")

except InvalidCredentialsError as e:
    print(e)

else:
    print("Username and Password is Correct!")

finally:
    print("Login Process Completed!")
'''

# 9.Handle malformed JSON using json.JSONDecodeError.
'''
import json

json_data = input("Enter Student Details in JSON Format :")

try:
    data = json.loads(json_data)

except json.JSONDecodeError as e:
    print("Invalid JSON data : ", e)

else:
    print("JSON Data :- ", data)

finally:
    print("JSON processing completed!")
'''

# Write a simple try-catch block in a python programming language.
'''
a = int(input("Enter First number : "))
b = int(input("Enter second number : "))

try:
    result = a / b

except ZeroDivisionError as e:
    print("Number can't divide by zero", e)

else:
    print(f"Division of {a} and {b} is : {result}")

finally:
    print("Program Completed !")
'''

# Write a program that reads from a file and handles all possible exceptions that might occur. 
'''
filename = input("Enter file name : ")

try:
    with open(filename, 'r') as file:
        result = file.read()

except FileNotFoundError as e:
    print("File Not Found", e)

else:
    print(result)

finally:
    print("Program Completed !")
'''