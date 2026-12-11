# Find the factorial of a number.
'''
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

n = int(input("Enter a number: "))
print(f"Factorial:, {factorial(n)}")
'''

# Swap two numbers.
'''
a , b = 10, 20
print("Before swap")
print(a)
print(b)

a, b = b, a

print("After swap")
print(a)
print(b)
'''

# Reverse an integer.
'''
n = int(input("Enter any number : "))

reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print(reverse)
'''

# Check whether a number is a palindrome.
'''
def palindrome(num):
    original = num
    reverse = 0
    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    if reverse == original:
        print("Palindrome")
    else:
        print("No Palindrome")

num = int(input("Enter any Number : "))
palindrome(num)
'''

# Check whether a number is prime.
'''
def prime_num(num):
    is_prime = num > 1
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print("prime number")
    else:
        print("Not a prime number")

n = int(input("Enter any Number : "))
prime_num(n)
'''

# Print prime numbers within a given range.
'''
def prime_num(start, end):
    prime_nums = []
    for num in range(start, end+1):
        is_prime = start > 1
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break 
        if is_prime:
            prime_nums.append(num)
    print(f"List of Prime Numbers : {prime_nums}")

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

prime_num(start, end)
'''

# Find the sum of digits of a number.
'''
def sum_of_num(num):
    total = 0
    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    print(f"Sum of digits of number is : {total}")

num = int(input("Enter any number : "))
sum_of_num(num)
'''

# Count the digits in a number.
'''
def count_num(num):
    num = abs(num)

    if num == 0:
        count = 0
    else:
        count = 0
        while num > 0:
            digit = num % 10
            count += 1
            num = num // 10
        print(f"count : {count}")

num = int(input("Enter any number : "))
count_num(num)
'''

# Generate the Fibonacci series.
'''
def fibonacci(num):
    a, b = 0, 1
    print(a, end=" ")
    print(b, end=" ")
    for i in range(num):
        c = a+b
        print(c, end=" ")
        a, b = b, c
        
num = int(input("Enter number : "))
fibonacci(num)
'''

# Find the factorial of a number.
'''
def factorial(num):
    if num == 0 or num == 1:
        return 1
    return num * factorial(num-1)

num = int(input("Enter number : "))
print(factorial(num))
'''

# Count character frequency
'''
def frequency(word):
    freq = {}
    for ch in word.lower():
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    print(freq)

word = input("Enter any word / String : ")
frequency(word)
'''

# Find duplicate characters
'''
def duplicate_char(word):
    freq = {}

    for ch in word.lower():
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    duplicate = [ch for ch, count in freq.items() if count > 1]

    print(f"Duplicate characters in the word are : {duplicate}")

word = input("Enter any word / String : ")
duplicate_char(word)
'''

# Check anagram
'''
s1 = "listen" 
s2 = "silent"

freq1 = {}
freq2 = {}
for ch in s1:
    freq1.get(ch, 0) + 1

for ch in s2:
    freq1.get(ch, 0) + 1

if freq1 == freq2:
    print("Anagram")
else:
    print("Not Anagram")
'''

# Check whether a number is an Armstrong number.
'''
n = 153
original = n
temp = n
count = 0

while temp > 0:
    count += 1
    temp = temp // 10

total = 0
while n > 0:
    digit = n % 10
    total += digit ** count
    n = n // 10

if total == original:
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")
'''

# Find first non-repeating character
'''
s = "swiss"
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0)+1

for ch in s:
    if freq[ch] == 1:
        print(ch)
        break
'''

#  Find duplicate elements in a list
'''
n = [1, 2, 3, 2, 4, 1, 5]

freq = {}
duplicate = []

for num in n:
    freq[num] = freq.get(num, 0)+1

for num in n:
    if freq[num] > 1 and num not in duplicate:
        duplicate.append(num)

print(list(duplicate))
'''

#  Remove duplicates from a list
'''
n = [1, 2, 2, 3, 1, 4]
result = []

for num in n:
    if num not in result:
        result.append(num)

print(result)
'''

# Find missing number
'''
nums = [1, 2, 3, 4, 6]
n = 6

total = n * (n + 1) // 2

total_sum = 0
for num in nums:
    total_sum += num

missing_num = total - total_sum
print(f"Missing Number is : {missing_num}")
'''

# Find common elements
'''
a = [1, 2, 3, 4] 
b = [3, 4, 5, 6]

common = []
for el in a:
    if el in b and el not in common:
        common.append(el)

print(common)
'''

#  Merge two sorted lists
'''
a = [1, 3, 5] 
b = [2, 4, 6]

i = j = 0
result = []

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        result.append(a[i])
        i += 1
    else:
        result.append(b[j])
        j += 1

result.extend(a[i:])
result.extend(b[j:])

print(result)
'''

# Sort a list without sort()
'''
nums = [5, 2, 8, 1, 3]
n = len(nums)

for i in range(n):
    for j in range(n - i - 1):
        if nums[j] > nums[j+1]:
            nums[j], nums[j+1] = nums[j+1], nums[j]

print(nums)
'''

# Move zeros to the end
'''
nums = [0, 1, 0, 3, 12]

# result = [x for x in nums if x != 0]
# result += [0] * (len(nums) - len(result))
# print(result)

pos = 0
for i in range(len(nums)):
    if nums[i] != 0:
        nums[pos] = nums[i]
        pos += 1

while pos < len(nums):
    nums[pos] = 0
    pos += 1

print(nums)
'''

# Find pairs with a target sum

nums = [2, 7, 11, 15, 3, 6] 
target = 10

seen = set()

for x in nums:
    y = target - x
    if y in seen:
        print(y, x)
        break
    seen.add(x)
