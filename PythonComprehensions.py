# Q1: Generate a list of squares of numbers from 1 to 10.
'''
print([num**2 for num in range(1, 11)])
'''

# Q2: Get all even numbers between 1 and 20.
'''
print([num for num in range(1, 21) if num % 2 == 0])
'''

# Q3: Convert a list of strings to uppercase.

'''
words = ["python", "java", "c++", "javascript"]

print([word.upper() for word in words])
'''

# Q4: Extract all vowels from a string.

'''
text = "Hello Python"

print([ch for ch in text.lower() if ch in "aeiou"])
'''

# Q5: Create a list of tuples (number, square) for numbers from 1 to 5

'''
print([(i, i**2)for i in range(1, 6)])
'''

# Q6: Get unique vowels from a sentence.

'''
text = "Hello Python"

print({ch for ch in text.lower()} if ch in "aeiou"])
'''

# Q7: Find all unique words from a list, ignoring case.

'''
words = ["Python","java","PYTHON","Java","C++","python","JavaScript","javascript","HTML","html","CSS","css","Python","JAVA"]

print({word.lower() for word in words})
'''

# Q8: Create a set of squares for numbers 1 to 5.
'''
print({i**2 for i in range(1, 6)})
'''

# Q9: Extract unique consonants from a string.

'''
text = "Hello Python"

print({ch for ch in text.lower() if ch.isalpha() and ch not in "aeiou"})
'''

# Q10: Get set of first letters of each word in a sentence.

'''
words = ["python", "java", "c++", "javascript"]

print({word[0]for word in words})
'''

# Q11: Map numbers 1 to 5 to their cubes.

'''
print({i : i**3 for i in range(1, 6)})
'''

# Q12: Swap keys and values in a dictionary.

'''
student = {
    "name": "Mayank",
    "city": "Indore",
    "course": "Python"
}

print({value : key for key, value in student.items()})
'''

# Q13: Filter dictionary to keep only items with value > 2.

'''
numbers = {"a": 1,"b": 2,"c": 3,"d": 4,"e": 5}

print({key : value for key, value in numbers.items() if value > 2})
'''

# Q14: Create a dictionary of characters and their ASCII values.
'''
print({chr(i):i for i in range(65, 91)})
'''

# Q15: Map each word in a list to its length.

'''
words = ["python", "java", "c++", "javascript"]

print({word:len(word) for word in words})
'''

# Q16: Flatten a 2D list.

'''
lst = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]

print([j for i in lst for j in i])
'''

# Q17: Create a multiplication table (1â€“3 Ã— 1â€“3) as list of tuples.

'''
print([(i, j , i*j) for i in range(1, 4) for j in range(1, 4)])
'''

# Q18: Transpose a matrix using comprehension.

'''
matrix = [[1, 2, 3],[4, 5, 6]]
Skip For Now
'''

# Q19: Get all combinations of two lists.

'''
list1 = [1, 2]
list2 = ["A", "B"]

print([(i,j)for i in list1 for j in list2])
'''

# Q20: Flatten and square elements of a nested list.

'''
lst = [[1, 2, 3],[4, 5],[6, 7, 8]]

print([j**2 for i in lst for j in i])
'''

# Q21: Filter only positive numbers from a list.

'''
nums = [-3, -1, 0, 2, 5]

print([n for n in nums if n > 0])
'''

# Q22: Get squares of even numbers only.
'''
print([i**2 for i in range(1, 11) if i%2 == 0])
'''

# Q23: Remove empty strings from a list.
'''
lst = ["apple", "", "banana", "", "cherry"]

print([word for word in lst if len(word)>0])
'''

# Q24: Count frequency of each character in a string.
'''
text = "hello"

print({ch : text.count(ch) for ch in set(text)})
'''

# Q25: Convert Celsius list to Fahrenheit.
'''
Skip For Now
'''

# Q26: Get all words longer than 3 letters from a sentence.
'''
sentence = "Python list comprehensions are powerful"

print([word for word in sentence.split() if len(word)>3])
'''

# Q27: Create dictionary with squares only for odd numbers.
'''
print({i : i**2 for i in range(1,11) if i%2!=0})
'''

# Q28: Extract all digits from a string.
'''
text = "abc123xyz45"

print([digit for digit in text if digit.isdigit()])
'''

# Q29: Create list of reversed strings
'''
words = ["cat", "dog", "bird"]

print([word[::-1] for word in words])
'''

# Q30: Generate list of all lowercase letters except vowels.

'''
print([chr(ch) for ch in range(97, 123) if chr(ch) not in "aeiou"])
'''






