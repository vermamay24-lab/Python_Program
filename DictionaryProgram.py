#Create a dictionary containing information about a student:

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python'}

print(student)
'''

# Access a Value From a dictionary

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python'}

print(student['name'])
'''

# Access multiple Values From a dictionary

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python'}

print("Name : ", student['name'])
print("Age : ", student['age'])
print("Course : ", student['course'])
'''

# Add a New Key-Value Pair

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python'}

student['city'] = 'Indore'

print(student)
'''

# Update a Value in the dictionary

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python'}

student['age'] = 23

print(student)
'''

# Remove a Key-Value Pair

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

del student['city']

print(student)
'''

# Remove a Key Using pop()

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

print("Removed Value : ", student.pop('age'))

print(student)
'''

# Safely Remove a User-Provided Key

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

key = input("Enter key to remove : ")

if key in student:
    print("Removed Value is : ", student.pop(key))
    print("Updated dictionary is : ", student)
else:
    print("Key not found")
'''

# Check Whether a Key Exists

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

key = input("Enter key : ")

if key in student:
    print("Key exists")
else:
    print("Key doesn't exist")
'''

# Check Whether a Value Exists

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

value = input("Enter value : ")

if value.isdigit():
    value = int(value)
    
if value in student.values():
    print("Value exists")
else:
    print("Value doesn't exist")
'''

# Get All Keys From a dictionary

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

result = student.keys()

print(result)
'''

# Get All Values From a dictionary

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

result = student.values()

print(result)
'''

# Get All Key-Value Pairs

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

print(student.items())
'''

# Count the Number of Key-Value Pairs

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

print("Number of key-value pairs : ", len(student))
'''

# Check Whether the Dictionary Is Empty
'''
student = {}

if len(student) == 0:
    print("Dictionary is Empty")
else:
    print("Dictionary is not Empty")
'''

# Clear All Key-Value Pairs

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

result = student.clear()

print(student)
'''

# Create a separate copy of this dictionary and store it in another variable.

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

student1 = student.copy()

print("Original Dictionary : ", student)
print("Copied Dictionary : ", student1)
'''

# Create a separate copy and then change the age in the copy to 23.

'''
student = {'name' : 'Mayank', 'age' : 22, 'course' : 'Python', 'city' : 'Indore'}

student1 = student.copy()

student1['age'] = 23

print("Original Dictionary : ", student)
print("Copied Dictionary : ", student1)
'''

# Merge Two Dictionaries

'''
student = {
    'name': 'Mayank',
    'age': 22
}

course = {
    'course': 'Python',
    'duration': 6
}

new_dict = {}

for key, value in student.items():
    new_dict[key] = value

for key, value in course.items():
    new_dict[key] = value

print("Merged Dictionary : ", new_dict)
'''

# Find Common Keys Between Two Dictionaries
'''
student = {
    'name': 'Mayank',
    'age': 22,
    'course': 'Python'
}

details = {
    'age': 22,
    'course': 'Python',
    'city': 'Indore'
}

new_set = set()

for key in student:
    if key in details:
        new_set.add(key)

print("Common keys : ", new_set)
'''

# Find the key-value pairs that are exactly the same in both dictionaries.

'''
student = {
    'name': 'Mayank',
    'age': 22,
    'course': 'Python'
}

details = {
    'age': 22,
    'course': 'Java',
    'city': 'Indore'
}

new_dict = {}

for key, value in student.items():
    if key in details and details[key] == value:
        new_dict[key] = value

print("Common key-value Pairs : ", new_dict)
'''

# Find Keys With Even Values

'''
data = {
    'a': 10,
    'b': 15,
    'c': 22,
    'd': 31,
    'e': 40
}

new_set = set()

for key in data:
    if data[key] % 2 == 0:
        new_set.add(key)

print(new_set)
'''

# Find Keys With Odd Values

'''
data = {
    'a': 10,
    'b': 15,
    'c': 22,
    'd': 31,
    'e': 40
}

new_set = set()

for key in data:
    if data[key] % 2 != 0:
        new_set.add(key)

print(new_set)
'''

# Find the Key With the Largest Value

'''
data = {
    'a': 10,
    'b': 15,
    'c': 22,
    'd': 40,
    'e': 31
}

key_of_larg_val = None
larg_val = None

for key in data:
    if key_of_larg_val is None or data[key] > larg_val:
        larg_val = data[key]
        key_of_larg_val = key

if key_of_larg_val is None or larg_val is None:
    print("Empty Dictionary")
else:
    print("key with largest value : ", key_of_larg_val)
    print("Largest Value : ", larg_val)
'''

# Find the Key With the Smallest Value

'''
data = {
    'a': 35,
    'b': 15,
    'c': 22,
    'd': 40,
    'e': 10
}

key_of_small_val = None
small_val = None

for key in data:
    if key_of_small_val is None or data[key] < small_val:
        small_val = data[key]
        key_of_small_val = key

if key_of_small_val is None or small_val is None:
    print("Empty Dictionary")
else:
    print("key with smallest value : ", key_of_small_val)
    print("smallest Value : ", small_val)
'''

# Count Even and Odd Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

count_even = 0
count_odd = 0

for key in data:
    if data[key] % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

if len(data) == 0:
    print("Empty dictionary")
else:
    if count_even != 0:
        print("Even Values : ", count_even)
    if count_odd != 0:
        print("Odd Values : ", count_odd)
'''

# Find the Sum of All Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

sum_of_val = 0

for key in data:
    sum_of_val += data[key]

if len(data) == 0:
    print("Empty dictionary")
else:
    print("Sum of Values : ", sum_of_val)
'''

# Find the Average of All Values

'''
data = {'a': 10, 'b': 20, 'c': 30, 'd': 40}

sum_of_val = 0
average = 0

for key in data:
    sum_of_val += data[key]

if len(data) == 0:
    print("Empty dictionary")

else:
    average = sum_of_val / len(data)
    print("Average of Values : ", average)
'''

# Find the Number of Even and Odd Keys

'''
data = {10: "a", 15: "b", 22: "c", 31: "d", 40: "e"}

count_even = 0
count_odd = 0

for key in data:
    if key % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

if len(data) == 0:
    print("Empty Dictionary")
else:
    if count_even != 0:
        print("Even keys : ", count_even)
    if count_odd != 0:
        print("Odd keys : ", count_odd)
'''

# Create a Dictionary of Even Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

even_val = {}

for key in data:
    if data[key] % 2 == 0:
        even_val[key] = data[key]

if len(data) == 0:
    print("Empty Dictionary")
else:
    if len(even_val) == 0:
        print("No even values")
    else:
        print("Dictionary of Even Values : ", even_val)
'''

# Create a Dictionary of Odd Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

odd_val = {}

for key in data:
    if data[key] % 2 != 0:
        odd_val[key] = data[key]

if len(data) == 0:
    print("Empty Dictionary")
else:
    if len(odd_val) == 0:
        print("No odd values")
    else:
        print("Dictionary of Odd Values : ", odd_val)
'''

# Find the Key With the Largest Even Value

'''
data = {'a': 15, 'b': 22, 'c': 40, 'd': 31, 'e': 50, 'f': 18}

larg_even_key = None
larg_value = None

for key in data:
    if data[key] % 2 == 0:
        if larg_even_key is None or data[key] > larg_value:
            larg_value = data[key]
            larg_even_key = key

if len(data) == 0:
    print("Empty Dictionary")
else:
    if larg_even_key is None:
        print("No Largest Even key-value is found")
    else:
        print(larg_even_key)
        print(larg_value)
'''

# Find the Key With the Smallest Odd Value

'''
data = {'a': 15,'b': 22,'c': 9,'d': 31,'e': 40,'f': 17}

smallest_odd_value = None
smallest_key = None

for key in data:
    if data[key] % 2 != 0:
        if smallest_odd_value is None or smallest_odd_value > data[key]:
            smallest_odd_value = data[key]
            smallest_key = key

if len(data) == 0:
    print("Empty Dictionary")
else:
    if smallest_odd_value is None:
        print("No Odd value found")
    else:
        print("Smallest Odd Key : ", smallest_key)
        print("Smallest Odd value :", smallest_odd_value)
'''

# Find the Sum of Even Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

sum_of_even = 0
found_even = False

for key in data:
    if data[key] % 2 == 0:
        sum_of_even += data[key]
        found_even = True

if len(data) == 0:
    print("Empty Dictionary")
else:
    if found_even == False:
        print("No Even Value found")
    else:
        print("Sum of Even Values : ", sum_of_even)
'''

# Find the Sum of Odd Values

'''
data = {'a': 10, 'b': 15, 'c': 22, 'd': 31, 'e': 40}

sum_of_odd = 0
found_odd = False

for key in data:
    if data[key] % 2 != 0:
        sum_of_odd += data[key]
        found_odd = True

if len(data) == 0:
    print("Empty Dictionary")
else:
    if found_odd == False:
        print("No Odd Values found")
    else:
        print("Sum of Odd Values : ", sum_of_odd)
'''

# Find the Difference Between Largest and Smallest Values

'''
data = {'a': 10,'b': 25,'c': 5,'d': 40,'e': 30}

largest_val = None
smallest_val = None

for key in data:
    if largest_val is None or data[key] > largest_val:
        largest_val = data[key]

    if smallest_val is None or data[key] < smallest_val:
        smallest_val = data[key]

if len(data) == 0:
    print("Empty Dictionary")
else:
    print(largest_val-smallest_val)
'''

# Find All Keys Having the Same Value

'''
data = {'a': 10,'b': 20,'c': 10,'d': 30,'e': 20}

num = int(input("Enter value : "))
new_set = set()

for key in data:
    if data[key] == num:
        new_set.add(key)

if len(data) == 0:
    print('Empty Dictionary')
else:
    if len(new_set) == 0:
        print("No Keys having same values")
    else:
        print(f"Keys with value {num} : {new_set}")
'''

# Find Duplicate Values(all values that appear more than once.)
'''
data = {'a': 10,'b': 20,'c': 10,'d': 30,'e': 20,'f': 40}

seen = set()
duplicate = set()

for key in data:
    if data[key] in seen:
        duplicate.add(data[key])
    else:
        seen.add(data[key])

if len(data) == 0:
    print("Empty dictionary")
else:
    if len(duplicate) == 0:
        print("No Duplicate values found")
    else:
        print("Duplicate values : ", duplicate)
'''

# Remove All Duplicate Values

'''
data = {'a': 10,'b': 20,'c': 10,'d': 30,'e': 20,'f': 40}

seen = set()
duplicate = set()

for key in data:
    if data[key] in seen:
        duplicate.add(data[key])
    else:
        seen.add(data[key])

unique = {}

for key in data:
    if data[key] not in duplicate:
        unique[key] = data[key]

if len(data) == 0:
    print("Empty dictionary")
else:
    if len(unique) == 0:
        print("No Unique values found")
    else:
        print("Unique values : ", unique)
'''

# Create a new dictionary containing only the key-value pairs whose values are:even AND appear exactly once

'''
data = {'a': 10,'b': 15,'c': 22,'d': 15,'e': 40,'f': 22,'g': 50}

seen = set()
duplicate = set()

for key in data:
    if data[key] % 2 == 0:
        if data[key] in seen:
            duplicate.add(data[key])
        else:
            seen.add(data[key])

unique_even = {}

for key in data:
    if data[key] % 2 == 0:
        if data[key] not in duplicate:
            unique_even[key] = data[key]

if len(data) == 0:
    print("Empty Dictionary")
else:
    if len(unique_even) == 0:
        print("No Even and Unique key-value pair found")
    else:
        print("Even and Unique key-value pairs : ", unique_even)
'''