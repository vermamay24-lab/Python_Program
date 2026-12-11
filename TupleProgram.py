# Write a Python program to:
'''
    Print the first element
    Print the last element
    Print the first three elements
    Print the tuple in reverse order
'''

'''
t = (10, 20, 30, 40, 50)

print(t[0])
print(t[-1])
print(t[0:3])
print(t[::-1])
'''

# Tuple Unpacking

'''
t = (10, 20, 30)

(a, b, c) = t

print(a)
print(b)
print(c)
'''

# Tuple Unpacking with *

'''
t = (10, 20, 30, 40, 50)

(a, b, *c) = t

print(a)
print(b)
print(c)
'''

# Tuple Concatenation

'''
t1 = (10, 20, 30)
t2 = (40, 50, 60)

t = t1 + t2

print(t)
'''

# Tuple Repetition

'''
t = (1, 2, 3)

t1 = t*3

print(t1)
'''

# Take a input from user and Check if an Element Exists

'''
t = (10, 20, 30, 40, 50)

num = int(input("Enter any number : "))

if num in t:
    print(f"{num} exists in the tuple")
else:
    print(f"{num} not exists in the tuple")
'''

# Ask the user to enter a number and find how many times that number appears in the tuple.

'''
t = (10, 20, 10, 30, 10, 40, 20)

num = int(input("Enter any number : "))

count_num = t.count(num)

print(f"{num} appears {count_num} times")
'''

# Find the Index of an Element

'''
t = (10, 20, 30, 40, 50)

num = int(input("Enter any number : "))

index_num = t.index(num)

print(f"index of {num} is {index_num}")
'''

# Find the Length Without len()

'''
t = (10, 20, 30, 40, 50)

count = 0

for el in t:
    count += 1

print(f"Length of tuple is : {count}")
'''

# Find the Largest Element Without max()

'''
t = (25, 10, 45, 30, 15)

largest_el = t[0]

for el in t:
    if el > largest_el:
        largest_el = el

print(f"Largest element in thetuple is : {largest_el}")
'''

# Find the Smallest Element Without min()

'''
t = (25, 10, 45, 30, 15)

smallest_el = t[0]

for el in t:
    if el < smallest_el:
        smallest_el = el

print(f"Smallest element in the tuple is : {smallest_el}")
'''

# Find Even and Odd Elements

'''
t = (10, 15, 22, 33, 40, 51, 60)

even_list = []
odd_list = []

for el in t:
    if el % 2 == 0:
        even_list.append(el)
    else:
        odd_list.append(el)

print(f"List of even numbers : {even_list}")
print(f"List of odd numbers : {odd_list}")
'''

# Find the Sum of Tuple Elements

'''
t = (10, 20, 30, 40, 50)

sum_of_tuple = 0

for el in t:
    sum_of_tuple += el

print(f"Sum of Tuple Elements is : {sum_of_tuple}")
'''

# Find the Product of Tuple Elements

'''
t = (2, 3, 4, 5)

product_of_tuple = 1

for el in t:
    product_of_tuple *= el

print(f"Sum of Tuple Elements is : {product_of_tuple}")
'''

# Find Positive, Negative and Zero

'''
t = (10, -5, 20, -15, 0, 30, -8)

positive_el = []
negative_el = []
zero_el = []

for el in t:
    if el == 0:
        zero_el.append(el)
    elif el > 0:
        positive_el.append(el)
    else:
        negative_el.append(el)

print(f"List of Positive elements : {positive_el}")
print(f"List of Negative elements : {negative_el}")
print(f"List of Zero elements : {zero_el}")
'''

# Find Duplicate Elements

'''
t = (10, 20, 30, 20, 40, 10, 50, 30)

frequency = {}

for el in t:
    if el in frequency:
        frequency[el] += 1
    else:
        frequency[el] = 1

duplicate_el = []

for el, count in frequency.items():
    if count > 1:
        duplicate_el.append(el)

print(f"Duplicate Elements in the tuple is : {duplicate_el}")
'''

# Find the First Non-Repeating Element

'''
t = (10, 20, 10, 30, 20, 40)

frequency = {}

for el in t:
    if el in frequency:
        frequency[el] += 1
    else:
        frequency[el] = 1

for el, count in frequency.items():
    if count == 1:
        print(f"First Non-Repeating Element : {el}")
        break
'''

# Find the Second Largest Element

'''
t = (10, 25, 5, 40, 30)

largest_el = None
second_largest = None

for el in t:
    if largest_el is None or el > largest_el:
        second_largest = largest_el
        largest_el = el
    elif second_largest is None or el > second_largest:
        second_largest = el

print(f"Second Largest element in the tuple is : {second_largest}")
'''

# Find the Second Smallest Element

t = (10, 25, 5, 40, 30)

smallest_el = None
second_smallest = None

for el in t:
    if smallest_el is None or el < smallest_el:
        second_smallest = smallest_el
        smallest_el = el
    elif second_smallest is None or el < second_smallest:
        second_smallest = el

print(f"Second Smallest element in the tuple is : {second_smallest}")
