# Write a lambda function that takes one number and returns its square
'''
square = lambda a : a * a
print(square(5))
'''

# Write a lambda function that takes two numbers and returns their sum.
'''
Sum = lambda a, b : a+b
print(Sum(10, 20))
'''

# Write a lambda function that takes one number and returns its cube.
'''
cube = lambda a : a ** 3
print(cube(4))
'''

# Write a lambda function that takes one number and returns:Even or Odd
'''
result = lambda a : "Even" if a % 2 == 0 else "Odd"
print(result(5))
'''

# Write a lambda function that takes two numbers and returns the greater number.
'''
result = lambda a, b : a if a > b else b
print(result(10, 25))
'''

# Write a lambda function that takes two numbers and returns their difference, but always as a positive value.
'''
result = lambda a, b : a-b if a > b else b-a
print(result(10, 25))
'''

# Use map() and lambda to double every number.
'''
numbers = [1, 2, 3, 4, 5]
result = map(lambda num : num*2, numbers)
print(list(result))
'''

# Use map() + lambda to find the square of every number.
'''
numbers = [2, 3, 4, 5]
result = map(lambda num : num**2, numbers)
print(list(result))
'''

# Use map() + lambda to find the cube of every number.
'''
numbers = [1, 2, 3, 4, 5]
result = map(lambda num : num**3, numbers)
print(list(result))
'''

# Use map() + lambda to add 5 to every number.
'''
numbers = [10, 20, 30, 40]
result = map(lambda num : num + 5, numbers)
print(list(result))
'''

# Use map() + lambda to return:Even or Odd
'''
numbers = [1, 2, 3, 4, 5]
result = map(lambda num : "Even" if num % 2 == 0 else "Odd", numbers)
print(list(result))
'''

# Use map() + lambda to return:Pass if num is greater than 20 else fail
'''
numbers = [10, 15, 20, 25, 30]
result = map(lambda num : "Pass" if num >= 20 else "Fail", numbers)
print(list(result))
'''

# Use map() + lambda to add the corresponding elements of both lists.
'''
list1 = [1, 2, 3, 4]
list2 = [10, 20, 30, 40]
result = map(lambda a, b : a+b, list1, list2)
print(list(result))
'''

# Use map() + lambda to divide every number by 10.
'''
numbers = [10, 20, 30, 40, 50]
result = map(lambda a : a/10, numbers)
print(list(result))
'''

# Use map() + lambda to: multiply each number by 2 then add 5
'''
numbers = [5, 10, 15, 20, 25]
result = map(lambda a : a*2+5, numbers)
print(list(result))
'''

# Use map() + lambda to return the square of even numbers and the cube of odd numbers.
'''
numbers = [2, 5, 8, 11, 14]
result = map(lambda num : num**2 if num % 2 == 0 else num**3, numbers)
print(list(result))
'''

# Use filter() + lambda to select only the even numbers.
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = filter(lambda a : a % 2 == 0, numbers)
print(list(result))
'''

# Use filter() + lambda to select numbers greater than 25.
'''
numbers = [10, 15, 20, 25, 30, 35, 40]
result = filter(lambda a : a > 25, numbers)
print(list(result))
'''

# Use filter() + lambda to select only the numbers that are divisible by 3.
'''
numbers = [5, 12, 18, 21, 30, 7, 44]
result = filter(lambda a : a % 3 == 0, numbers)
print(list(result))
'''

# Use filter() + lambda to select numbers that are: greater than 20 AND even.
'''
numbers = [10, 15, 20, 25, 30, 35, 40]
result = filter(lambda a : a > 20 and a % 2 == 0, numbers)
print(list(result))
'''

# Use filter() + lambda to select numbers that are: divisible by 5 AND greater than 15.
'''
numbers = [5, 10, 15, 20, 25, 30, 35, 40]
result = filter(lambda a : a % 5 == 0 and a > 15, numbers)
print(list(result))
'''

# Use filter() + lambda to select numbers that are: less than 15 OR greater than 30.
'''
numbers = [5, 10, 15, 20, 25, 30, 35, 40]
result = filter(lambda a : a < 15 or a > 30, numbers)
print(list(result))
'''

# Use filter() + lambda to select students' marks that are 60 or above.
'''
marks = [35, 67, 82, 45, 91, 28, 76, 50]
result = filter(lambda a : a >= 60, marks)
print(list(result))
'''

# Use filter() + lambda to select marks that are: greater than or equal to 50 AND even.
'''
marks = [35, 67, 82, 45, 91, 28, 76, 50]
result = filter(lambda a : a >= 50 and a % 2 == 0, marks)
print(list(result))
'''

# Use reduce() + lambda to find the sum of all numbers
'''
from functools import reduce
numbers = [1, 2, 3, 4, 5]
result = reduce(lambda a, b : a + b, numbers)
print(result)
'''

# Use reduce() + lambda to find the product of all numbers.
'''
from functools import reduce
numbers = [1, 2, 3, 4, 5]
result = reduce(lambda a, b : a * b, numbers)
print(result)
'''

# Use reduce() + lambda to find the sum of all numbers.
'''
from functools import reduce
numbers = [10, 20, 30, 40]
print(reduce(lambda a, b : a + b, numbers))
'''

# Use reduce() + lambda to find the product of all numbers.
'''
from functools import reduce
numbers = [2, 3, 4, 5]
print(reduce(lambda a, b : a * b, numbers))
'''

# Use reduce() + lambda to subtract the numbers from left to right.
'''
from functools import reduce
numbers = [10, 5, 2]
print(reduce(lambda a, b : a-b, numbers))
'''

# Use reduce() + lambda to find the largest number.
'''
from functools import reduce
numbers = [2, 4, 6, 8]
print(reduce(lambda a, b : a if a > b else b, numbers))
'''

# Use reduce() + lambda to find the smallest number.
'''
from functools import reduce
numbers = [12, 5, 18, 7, 25, 10]
print(reduce(lambda a, b : a if a < b else b, numbers))
'''

# Mixed Problems: map(), filter(), reduce()

# Write a Python program using lambda + one of the functions you've learned to get:[1, 4, 9, 16, 25]
'''
numbers = [1, 2, 3, 4, 5]
result = map(lambda a : a**2, numbers)
print(list(result))
'''

# Write a Python program using a lambda function to filter out all numbers that are less than 10 from the given list.
'''
numbers = [5, 12, 7, 20, 3, 18, 10]
result = filter(lambda a : a >= 10, numbers)
print(list(result))
'''

# Write a Python program using a lambda function to find the product of all numbers in the given list.
'''
from functools import reduce
numbers = [2, 3, 4, 5]
result = reduce(lambda a, b : a * b, numbers)
print(result)
'''

# Write a Python program using a lambda function to convert each temperature from Celsius to Fahrenheit.
'''
temperatures = [0, 10, 20, 30, 40]
result = map(lambda a : (a * 9/5) + 32, temperatures)
print(list(result))
'''

# Write a Python program using a lambda function to find the total of all the numbers in the given list.
'''
from functools import reduce
numbers = [10, 20, 30, 40, 50]
print(reduce(lambda a, b : a+ b, numbers))
'''

# Write a Python program using a lambda function to select all the numbers that are divisible by 4 from the given list.
'''
numbers = [8, 11, 16, 20, 25, 32, 35, 40]
result = filter(lambda a : a % 4 == 0, numbers)
print(list(result))
'''

# Write a Python program using a lambda function to find the largest number from the given list.
'''
from functools import reduce
numbers = [25, 12, 48, 7, 35, 19]
result = reduce(lambda a, b: a if a > b else b, numbers)
print(result)
'''

# Write a Python program using a lambda function to find the average of all numbers in the given list.
'''
from functools import reduce
numbers = [10, 20, 30, 40, 50]
result = reduce(lambda a, b : a + b, numbers)/len(numbers)
print(result)
'''

# How to find the numbers which are more than 10 from a given sequence using filter()? 
'''
numbers = [5, 12, 8, 15, 20, 3, 18, 10, 25]
result = filter(lambda a : a > 10, numbers)
print(list(result))
'''

# How to return the list of double values using map() from a given sequence? 
'''
numbers = [2, 5, 8, 10, 15, 20]
result = map(lambda a : a*2, numbers)
print(list(result))
'''

# How to find the biggest value of given sequence numbers using reduce()? 
'''
from functools import reduce
numbers = [12, 45, 7, 89, 34, 56, 23]
result = reduce(lambda a, b :a if a > b else b, numbers)
print(result)
'''

# How to find the smallest value of given sequence numbers using reduce()?
'''
from functools import reduce
numbers = [42, 17, 8, 63, 25, 11, 39]
result = reduce(lambda a, b :a if a < b else b, numbers)
print(result)
'''

# How to find the total sum value of given sequence numbers using reduce()?
'''
from functools import reduce
numbers = [15, 25, 10, 30, 20, 5]
print(reduce(lambda a, b : a + b, numbers))
'''

