
# Pattern Printing 1
'''
n = 5

for i in range(n):
    for j in range(i+1):
        print("*", end = " ")
    print()
'''

# Pattern Printing 2
'''
n = 5

for i in range(n):
    for j in range(n-i):
        print("*", end = " ")
    print()   
'''

# Pattern Printing 3
'''
n = 5

for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()
for i in range(n-1):
    for j in range(n-(i+1)):
        print("*", end=" ")
    print()
'''

# Pattern Printing 4
'''
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()
'''

# Pattern Printing 5
'''
for i in range(1, 6):
    for j in range(1, i+1):
        print(i, end=" ")
    print()
'''

# Pattern Printing 6
'''
for i in range(1, 6):
    for j in range(i,0,-1):
        print(j, end=" ")
    print()
'''

# Pattern Printing 7
'''
n = 5

for i in range(n):
    for j in range(i+1):
        print(chr(65+j),end=" ")
    print()
'''

# Pattern Printing 8
'''
for i in range(1,6):
    for j in range(1,i+1):
        print(chr(64+i),end=" ")
    print()
'''

# Pattern Printing 9
'''
for i in range(1,6):
    for j in range(1,i+1):
        print(chr(70-j), end=" ")
    print()
'''

# Pattern Printing 10
'''
n = 5
for i in range(n):
    for j in range(n-(i+1)):
        print(" ",end=" ")
    for k in range(i+1):
        print("*",end=" ")
    print()
'''

# Pattern Printing 11
'''
n = 5
for i in range(n):
    for j in range(n-(i+1)):
        print(" ",end="")
    for k in range(2*i+1):
        print("*",end="")
    print()
'''

# Pattern Printing 12
'''
n = 5
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print("*",end="")
    for l in range(n-(i+1)):
        print("*",end="")
    print()
'''

# Pattern Printing 13
'''
n = 5
for i in range(n):
    for j in range(n-(i+1)):
        print(" ", end="")
    for k in range(i+1):
        print("*", end="")
    for l in range(i):
        print("*", end="")
    print()
for a in range(1,n):
    for b in range(a):
        print(" ",end="")
    for c in range(n-a):
        print("*",end="")
    for d in range(n-(a+1)):
        print("*",end="")
    print()
'''

# Pattern Printing 14
'''
n = 5
for i in range(n):
    for j in range(n-(i+1)):
        print(" ",end="")
    for k in range(2*i+1):
        if k == 0 or k == 2*i or i == n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
'''

# Pattern Printing 15
'''
n = 5
for i in range(n):
    for j in range(n-(i+1)):
        print(" ", end="")
    for k in range(2*i+1):
        if k == 0 or k == 2*i or i == n-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(1, n):
    for j in range(1,i+1):
        print(" ", end="")
    for k in range(2*(n-i)-1):
        if k == 0 or k == 2*(n-i)-2:
            print("*", end="")
        else:
            print(" ", end="")
    print()
'''
# Write a Python program to print all the numbers from 1 to 10.
'''
for i in range(1, 11, 1):
    print(i, end=" ")
'''

# Write a Python program to find the sum of all numbers from 1 to 100.
'''
sum = 0

for i in range(1, 101):
    sum += i

print(sum)
'''

# Write a Python program to print the multiplication table
# of a given number.
'''
n = int(input("Enter any number : "))

for i in range(1, 11):
    print(f"{n} * {i} = {n * i}")
'''

# Write a Python program to print the reverse string  of a
# given string in python.
'''
text = input("Enter any String : ")

reverse = ""

for i in text:
    reverse = i + reverse

print(reverse)
'''    
    
# Write a Python program to find the factorial of a
# number using a while loop. 
'''
n = int(input("Enter any number : "))

fact = 1

while n > 0:
    fact *= n
    n -= 1

print(fact) 
'''

# Write a Python program to generate the Fibonacci sequence
# up to n terms.
'''
n = int(input("Enter any number : "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
'''

# Write a Python program to reverse a given integer. 
'''
num = int(input("Enter a Number : "))

reverse = 0
num = n

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print(reverse)
'''

# Count the number of digits in a number
'''
num = int(input("Enter any number : "))

count_num = 0

while num > 0:
    num = num // 10
    count_num += 1
print(count_num)
'''

# Write a Python program to find the sum of the digits
# of a given number.
'''
num = int(input("Enter any number : "))

sum = 0

while num > 0:
    digit = num % 10 # 123%10=3
    sum += digit
    num = num // 10  # 123//10=12
print(sum)
'''

# Write a Python program to find the product of all digits of a given number.
'''
num = int(input("Enter any number : "))

product = 1

while num > 0:
    digit = num % 10
    product *= digit
    num = num // 10
    
print(product)
'''

# Write a Python program to check whether a given number is a Prime
# Number using a loop.

'''
n = int(input("Enter any number : "))

for num in range(2, n):

    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime == True:
        print(f"{num} is Prime Number")
'''

# Write a Python program to count the number of vowels and consonants
# in the following string: text = "pythondeveloper"
'''        
text = "pythondeveloper"

vowel_count = 0
consonant_count = 0

for ch in text:
    if ch in ('a', 'e', 'i', 'o', 'u'):
        vowel_count += 1
    else:
        consonant_count += 1
print(vowel_count)
print(consonant_count)
'''

# Check whether a number is a palindrome.
'''
n = int(input("Enter any number : "))

original = n

reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if reverse == original:
    print(f"{reverse} is Palindrome")
else:
    print(f"{reverse} is not Palindrome")
'''

# Check whether a number is an Armstrong number.
'''
n = int(input("Enter any number : "))

original = n
digits = len(str(n))
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** digits
    n = n // 10

if total == original:
    print("Armstrong number")
else:
    print("not a Armstrong number")
'''
    
# Count how many Armstrong numbers are present between 1 and 10000.
'''
n = int(input("Enter any number : "))

for num in range(1, n+1):
    digits = len(str(num))
    total = 0
    original = num
    
    while num > 0:
        digit = num % 10
        total = total + digit ** digits
        num = num // 10
    if total == original:
        print(f"{original} is Armstrong number")
'''

# Try writing a program to find Perfect Numbers from 1 to 1000.
'''
n = int(input("Enter any number: "))

for i in range(1, n): 
    factor_sum = 0
    for num in range(1, i):
        if i % num == 0:
            factor_sum += num
    if factor_sum == i:
        print(f"{i} is perfect number")
'''

# Write a program to check whether a number is a Strong Number.
'''
n = int(input("Enter any number: "))

original = n
factor_sum = 0

while n > 0:
    digit = n % 10
    fact = 1
    while digit > 0:
        fact *= digit
        digit -= 1
    factor_sum += fact
    n = n // 10
if factor_sum == original:
    print(f"{original} is Strong number")
else:
    print(f"{original} is not Strong number")
'''

# Largest Digit in a Number
'''
n = int(input("Enter any number: "))

largest_num = 0

while n > 0:
    digit = n % 10
    if digit > largest_num:
        largest_num = digit
    n = n // 10
print(largest_num)
'''

#Smallest Digit in a Number
'''
n = int(input("Enter any number : "))

smallest_num = 9

while n > 0:
    digit = n % 10
    if digit < smallest_num:
        smallest_num = digit
    n = n // 10
print(smallest_num)
'''

# Sum of Even Digits in a Number
'''
n = int(input("Enter any number: "))

sum_of_even_num = 0

while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        sum_of_even_num += digit
    n = n // 10
print(sum_of_even_num)
'''

# Sum of Odd Digits in a Number
'''
n = int(input("Enter any number: "))

sum_of_odd_num = 0

while n > 0:
    digit = n % 10
    if digit % 2 == 1:
        sum_of_odd_num += digit
    n = n // 10
print(sum_of_odd_num)
'''

# Count Even Digits in a Number
'''
n = int(input("Enter any number: "))

count_even_num = 0

while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        count_even_num += 1
    n = n // 10
print(count_even_num)
'''

# Count Even Digits in a Number
'''
n = int(input("Enter any number: "))

count_odd_num = 0

while n > 0:
    digit = n % 10
    if digit % 2 != 0:
        count_odd_num += 1
    n = n // 10
print(count_odd_num)
'''

# Largest Even Digit in a Number
'''
n = int(input("Enter any number : "))

largest_even_num = 0
found_even = False

while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        if digit > largest_even_num:
            largest_even_num = digit
        found_even = True
    n = n // 10
if found_even:
    print(largest_even_num)
else:
    print("Even number not found")
'''

# Second Largest Digit in a Number
'''
n = int(input("Enter any number : "))
largest_num = -1
second_largest_num = -1

if n == 0:
    print("Largest = 0")
    print("Second largest not found")
else:
    while n > 0:
        digit = n % 10
        if digit > largest_num:
            second_largest_num = largest_num
            largest_num = digit
        elif digit < largest_num and digit > second_largest_num:
            second_largest_num = digit
        n = n // 10
    print(f"{largest_num} is largest number")
    if second_largest_num == -1:
        print("Second largest number not found")
    else:
        print(f"{second_largest_num} is second largest number")
'''

# Second Smallest Digit in a Number
'''
n = int(input("Enter any number : "))

smallest = 10
second_smallest = 10

if n == 0:
    print("Smallest = 0")
    print("Second smallest not found")
else:
    while n > 0:
        digit = n % 10
        if digit < smallest:
            second_smallest = smallest
            smallest = digit
        elif digit > smallest and digit < second_smallest:
            second_smallest = digit
        n = n // 10
    print(f"{smallest} is smallest number")
    if second_smallest == 10:
        print("Second smallest number not found")
    else:
        print(f"{second_smallest} is second smallest number")
'''

# Largest Odd Digit in a Number
'''
n = int(input("Enter any number : "))

largest_odd = 0
found_odd = False

if n == 0:
    print("Odd Number not found")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 != 0:
            if digit > largest_odd:
                largest_odd = digit
            found_odd = True
        n = n // 10
    if found_odd:
        print(f"{largest_odd} is largest Odd number")
    else:
        print("Odd Number not found")
'''

# Smallest Even Digit in Number
'''
n = int(input("Enter any number : "))

smallest_even = 10
found_even = False

if n == 0:
    print(f"{n} is the smallest Even Number")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            if digit < smallest_even:
                smallest_even = digit
            found_even = True
        n = n // 10
    if found_even:
        print(f"{smallest_even} is smallest Even Number")
    else:
        print("Even Number not found")
'''

# Second Largest Even Digit in Number
'''
n = int(input("Enter any number : "))

largest_even_num = -1
second_largest_even_num = -1

if n == 0:
    print("0 is the largest Even Number")
    print("Second largest Even Number not found")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            if digit > largest_even_num:
                second_largest_even_num = largest_even_num
                largest_even_num = digit
            elif digit > second_largest_even_num and digit < largest_even_num:
                second_largest_even_num = digit
        n = n // 10
    if largest_even_num == -1:
        print("No Even Number found")
    elif largest_even_num != -1 and second_largest_even_num == -1:
        print(f"{largest_even_num} is largest Even Number")
        print("Second largest Even Number not found")
    else:
        print(f"{largest_even_num} is largest Even Number")
        print(f"{second_largest_even_num} is Second largest Even Number")
'''

# Write a program to find the second smallest unique even digit
# in a given number.
'''
n = int(input("Enter any number : "))

second_smallest_even_num = 10
smallest_even_num = 10

if n == 0:
    print("Second Smallest Even Number not found")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            if digit < smallest_even_num:
                second_smallest_even_num = smallest_even_num
                smallest_even_num = digit
            elif digit > smallest_even_num and digit < second_smallest_even_num:
                second_smallest_even_num = digit
        n = n // 10
    if smallest_even_num == 10:
        print("No Even Number found")
    elif second_smallest_even_num == 10:
        print("Second Smallest Even Number not found")
    else:
        print(f"{second_smallest_even_num} is Second Smallest Even Number")
'''

# Write a program to find the second largest unique odd digit
# in a given number.    
'''
n = int(input("Enter any number : "))

largest_odd = -1
second_largest = -1

if n == 0:
    print("Odd Number not found")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 != 0:
            if digit > largest_odd:
                second_largest = largest_odd
                largest_odd = digit
            elif digit < largest_odd and digit > second_largest:
                second_largest = digit
        n = n // 10
    if largest_odd == -1:
        print("Odd Number not found")
    elif second_largest == -1:
        print("Second largest odd Number not found")
    else:
        print(f"{second_largest} is Second largest Odd Number")
'''

# Second Smallest Odd Digit in Number
'''
n = int(input("Enter any Number : "))

smallest_odd = 10
second_smallest = 10

if n == 0:
    print("Odd Number not found")
else:
    while n > 0:
        digit = n % 10
        if digit % 2 != 0:
            if digit < smallest_odd:
                second_smallest = smallest_odd
                smallest_odd = digit
            elif digit > smallest_odd and digit < second_smallest:
                second_smallest = digit
        n = n // 10
    if smallest_odd == 10:
        print("Odd Number not found")
    elif second_smallest == 10:
        print("Second Smallest Odd Number not found")
    else:
        print(f"{second_smallest} is Second Smallest Odd Number")
'''

# Write a Python program to reverse a given integer. 
'''
num = int(input("Enter a Number : "))

reverse = 0
n = num

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print(reverse)
'''

# Write a program to check whether a given number is a Palindrome Number.
'''
n = int(input("Enter any number : "))

original = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse* 10 + digit
    n = n// 10
if reverse == original:
    print(f"{original} is Palindrome Number")
else:
    print(f"{original} is not Palindrome Number")
'''

# Sum of Prime Digits in Number
'''
n = int(input("Enter any number : "))

sum_of_prime = 0
is_prime = False
while n > 0:
    digit = n % 10
    if digit==2 or digit==3 or digit==5 or digit==7:
        sum_of_prime += digit
        is_prime = True
    n = n // 10
if is_prime:
    print(f"{sum_of_prime} is the Sum of Prime Digits")
else:
     print("Prime Digit not found")
'''

# Product of Even Digits in Number
'''
n = int(input("Enter any number : "))

product_of_even = 1

if n == 0:
    print("0 is the Product of Even Digits")
else:
    is_even = False
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            product_of_even *= digit
            is_even = True
        n = n // 10
    if is_even:
        print(f"Product of even digits = {product_of_even}")
    else:
        print("Even Digits not found")
'''

# Product of Odd Digits in Number
'''
n = int(input("Enter any number : "))

product_of_odd = 1

is_odd = False
while n > 0:
    digit = n % 10
    if digit % 2 != 0:
        product_of_odd *= digit
        is_odd = True
    n = n // 10
if is_odd:
    print(f"Product of Odd digits = {product_of_odd}")
else:
    print("Odd Digits not found")
'''

# Count Prime Digits in Number
'''
n = int(input("Enter any number : "))

count_prime = 0
is_prime = False
while n > 0:
    digit = n % 10
    if digit==2 or digit==3 or digit==5 or digit==7:
        count_prime += 1
        is_prime = True
    n = n // 10
if is_prime:
    print(f"Count of Prime Digits in Number is : {count_prime}")
else:
    print("Prime Digit not found")
'''

# Write a Python program to check whether a given
# number is a Spy Number or not.
''' 
n = int(input("Enter any number : "))

if n == 0:
    print("0 is a Spy Number")
else:
    original = n
    sum_of_num = 0
    product_of_num = 1

    while n > 0:
        digit = n % 10
        sum_of_num += digit
        product_of_num *= digit
        n = n // 10
    if sum_of_num == product_of_num:
        print(f"{original} is a Spy Number")
    else:
        print(f"{original} is not a Spy Number")
'''

# Write a Python program to check whether a given
# number is a Duck Number or not.
'''
n = int(input("Enter any number : "))

if n == 0:
    print("0 is not a Duck Number")
else:
    is_duck = False
    original = n
    while n > 0:
        digit = n % 10
        if digit == 0:
            is_duck = True
        n = n // 10
    if is_duck:
        print(f"{original} is a Duck Number")
    else:
        print(f"{original} is not a Duck Number")
'''

# Write a Python program to check whether a given
# number is a Neon Number or not.
'''
n = int(input(("Enter any number : ")))

if n == 0:
    print("0 is a Neon Number")
else:
    original = n
    sum_of_square_num = 0

    square_of_num = original * original
    while square_of_num > 0:
        num = square_of_num % 10
        sum_of_square_num += num
        square_of_num = square_of_num // 10
    if original == sum_of_square_num:
        print(f"{original} is a Neon Number")
    else:
        print(f"{original} is not a Neon Number")
'''

# Write a Python program to check whether a given number
# is an Automorphic Number or not.
'''
n = int(input("Enter any number : "))

if n == 0:
    print("0 is an Automorphic Number")
else:
    original = n
    count = 0
    while n > 0:
        count += 1
        n = n // 10
    square_of_num = original * original
    num = 10 ** count
    last_digits_of_square = square_of_num % num
    if original == last_digits_of_square:
        print(f"{original} is an Automorphic Number")
    else:
        print(f"{original} is not an Automorphic Number")
'''














