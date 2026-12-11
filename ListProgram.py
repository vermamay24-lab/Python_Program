# Print the first element

'''
numbers = [10, 20, 30, 40, 50]

print(numbers[0])
'''

# Print the last element

'''
numbers = [10, 20, 30, 40, 50]

print(numbers[-1])
'''

# Print the first three elements

'''
numbers = [10, 20, 30, 40, 50]

print(numbers[:3])
'''

# Print the list in reverse order

'''
numbers = [10, 20, 30, 40, 50]

print(numbers[::-1])
'''

# Add 50 to the end of the list.

'''
n = [10, 20, 30, 40]

n.append(50)

print(n)
'''

# Add 5 to the beginning of the list.

'''
n = [10, 20, 30, 40]

n.insert(0, 5)

print(n)
'''

# Remove 30 from the list.

'''
n = [10, 20, 30, 40]

n.remove(30)

print(n)
'''

# Print the final list.

'''
n = [10, 20, 30, 40]

n.append(50)
n.insert(0, 5)
n.remove(30)

print(n)
'''

# Insert 25 at index 2.
# Delete the element at index 4.
# Print the final list.

'''
n = [10, 20, 30, 40, 50]

n.insert(2, 25)
n.pop(4)

print(n)
'''

# Write a Python program to find the sum of all elements in the list.

'''
n = [10, 20, 30, 40, 50]

sum_of_list = 0
for el in n:
    sum_of_list += el

print(sum_of_list)
'''

# Write a Python program to find the largest element in the list.

'''
n = [25, 10, 45, 30, 15]

largest_el = n[0]

for el in n:
    if el > largest_el:
        largest_el = el

print(f"Largest Element is : {largest_el}")
'''

# Write a Python program to find the smallest element in the list.

'''
n = [25, 10, 45, 30, 15]

smallest_el = n[0]

for el in n:
    if el < smallest_el:
        smallest_el = el

print(smallest_el)
'''

# Write a Python program to find:
    # The number of even elements
    # The number of odd elements

'''
n = [10, 15, 22, 33, 40, 51, 60]

even_num_count = 0
odd_num_count = 0

for el in n:
    if el % 2 == 0:
        even_num_count += 1
    else:
        odd_num_count += 1

print(f"Count of Even number is : {even_num_count}")
print(f"Count of odd number is : {odd_num_count}")
'''

# Write a Python program to Find the Second Largest Element in list.

'''
n = [10, 25, 5, 40, 30]

largest_el = n[0]
second_el = n[1]

for el in n:
    if el > largest_el:
        second_el = largest_el
        largest_el = el
    elif el > second_el:
        second_el = el

print(f"Largest element in list is : {largest_el}")
print(f"Second largest element in list is : {second_el}")
'''

# Write a Python program to Find the Second Smallest Element in list.

'''
n = [10, 25, 5, 40, 30]

smallest_el = n[0]
second_el = n[1]

for el in n:
    if el < smallest_el:
        second_el = smallest_el
        smallest_el = el
    elif el < second_el:
        second_el = el

print(f"Smallest element in the list is : {smallest_el}")
print(f"Second Smallest element in the list is : {second_el}")
'''

# Write a Python program to find all elements that appear more than once.

'''
n = [10, 20, 30, 10, 20, 40, 10, 50, 30]

lst1 = []
lst2 = []

for el in n:
    if el not in lst1:
        lst1.append(el)
    elif el not in lst2:
        lst2.append(el)
        
print(f"List of Duplicate elements : {lst2}")
'''

# Find the elements that are present in both lists.

'''
list1 = [10, 20, 20, 30]
list2 = [20, 30, 40]

common_el = []

for el in list1:
    if el in list2:
        if el not in common_el:
            common_el.append(el)

print(common_el)
'''

# Merge two lists into one list without duplicates, while preserving the original order.

'''
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

merge_lists = []

for el in list1:
    if el not in merge_lists:
        merge_lists.append(el)

for el in list2:
    if el not in merge_lists:
        merge_lists.append(el)
            
print(merge_lists)
'''

# Create a new list containing the elements in reverse order.

'''
n = [10, 20, 30, 40, 50]

reverse_list = []

for el in n:
    reverse_list.insert(0, el)

print(reverse_list)
'''

# Write a Python program to find the index of 40 without using the index() method.

'''
n = [10, 20, 30, 40, 50]

target = int(input("Enter the element to find the index of that element : "))

count_index = 0
if target in n:
    for el in n:
        if el == target:
            break
        count_index += 1

    print(f"Index of {target} is : {count_index}")
else:
    print("Please enter valid element")
'''

# Write a Python program to find how many times 10 appears in the list.

'''
n = [10, 20, 10, 30, 10, 40, 20]

target = int(input("Enter the element to find the appearance of that element : "))
count = 0

if target in n:
    for el in n:
        if el == target:
            count += 1

    print(f"{count} times {target} appears in the list.")
else:
    print("Please enter valid element")
'''        

# Find the first element that repeats while scanning from left to right.

'''
n = [10, 20, 30, 20, 40, 10]

seen = []

for el in n:
    if el not in seen:
        seen.append(el)
    else:
        print(f"First element that repeats while scanning from left to right is : {el}")
        break
'''

# Find the First Non-Repeating Element in the List.

'''
n = [10, 20, 10, 30, 20, 40]

frequency = {}

for el in n:
    if el in frequency:
        frequency[el] += 1
    else:
        frequency[el] = 1
for el in frequency:
    if frequency[el] == 1:
        print(f"First Non-Repeating Element is : {el}")
        break
'''

# Write a Python program to remove all occurrences of 10 from the list.

'''
n = [10, 20, 10, 30, 10, 40, 20]

target = int(input("Enter the element to remove all occurrences from the list : "))
new_list = []

for el in n:
    if el != target:
        new_list.append(el)

print(f"New list : {new_list}")
'''

# Move All Zeros to the End

'''
n = [0, 10, 0, 20, 30, 0, 40]

new_list = []

for el in n:
    if el != 0:
        new_list.append(el)

for el in n:
    if el == 0:
        new_list.append(el)

print(new_list)
'''

# Separate Even and Odd Elements

'''
n = [10, 15, 22, 33, 40, 51, 60]

even_num = []
odd_num = []

for el in n:
    if el % 2 == 0:
        even_num.append(el)
    else:
        odd_num.append(el)

print(f"List of Even number : {even_num}")
print(f"List of Odd number : {odd_num}")
'''

# Ask the user to enter a number, then create a new list containing only the elements greater than that number.

'''
n = [10, 25, 5, 40, 30, 15]

target = int(input("Enter any number : "))
new_list = []

for el in n:
    if el > target:
        new_list.append(el)

print(new_list)
'''

# Ask the user to enter a number, then create a new list containing only the elements smaller than that number.

'''
n = [10, 25, 5, 40, 30, 15]

target = int(input("Enter any number : "))
new_list = []

for el in n:
    if el < target:
        new_list.append(el)

print(new_list)
'''

# Find Positive and Negative Numbers

'''
n = [10, -5, 20, -15, 0, 30, -8]

positive_num = []
negative_num = []
zero = []

for el in n:
    if el == 0:
        zero.append(el)
    elif el > 0:
        positive_num.append(el)
    else:
        negative_num.append(el)
        
print(f"List of Positive numbers : {positive_num}")
print(f"List of Negative numbers : {negative_num}")
print(f"List of zero : {zero}")
'''

# Find the Difference Between Largest and Smallest in the list.

'''
n = [10, 25, 5, 40, 30, 15]

smallest_num = n[0]
largest_num = n[0]

for el in n:
    if el > largest_num:
        largest_num = el
    elif el < smallest_num:
        smallest_num = el

difference = largest_num - smallest_num

print(f"Difference bteween largest and smallest element in list is : {difference}")
'''

# Find the average of all elements, then create a new list containing the elements that are equal to the average.

'''
n = [10, 20, 30, 40, 50]

sum_of_list = 0
new_list = []

for el in n:
    sum_of_list += el

average = sum_of_list / len(n)
for el in n:
    if el == average:
        new_list.append(el)

print(f"Average : {new_list}")
'''

# Find the Sum of Only Even Elements

'''
n = [10, 15, 20, 25, 30, 35, 40]

sum_of_even = 0

for el in n:
    if el % 2 == 0:
        sum_of_even += el

print(f"Sum of Even number is : {sum_of_even}")
'''

# Find the Sum of Only Odd Elements

'''
n = [10, 15, 20, 25, 30, 35, 40]

sum_of_odd = 0

for el in n:
    if el % 2 != 0:
        sum_of_odd += el

print(f"Sum of Odd number is : {sum_of_odd}")
'''

# Find the Sum of Positive Elements

'''
n = [10, -5, 20, -15, 30, -8, 40]

sum_of_positive = 0

for el in n:
    if el > 0:
        sum_of_positive += el

print(f"Sum of Positive number is : {sum_of_positive}")
'''

# Find the Sum of Negative Elements

'''
n = [10, -5, 20, -15, 30, -8, 40]

sum_of_negative = 0

for el in n:
    if el < 0:
        sum_of_negative += el

print(f"Sum of Negative number is : {sum_of_negative}")
'''

# Find the Product of All Elements

'''
n = [2, 3, 4, 5]

product_of_el = 1

for el in n:
        product_of_el *= el

print(f"Product of all element is : {product_of_el}")
'''

# Find the Largest Even Element

'''
n = [15, 22, 9, 40, 31, 18, 50]

largest_even_num = None

for el in n:
    if el % 2 == 0:
        if largest_even_num is None or el > largest_even_num:
            largest_even_num = el

print(f"Largest Even number is : {largest_even_num}")
'''

# Find the Smallest Odd Element

'''
n = [12, 25, 8, 17, 31, 6, 45]

smallest_odd_el = None

for el in n:
    if el % 2 != 0:
        if smallest_odd_el is None or el < smallest_odd_el:
            smallest_odd_el = el

print(f"Smallest Odd number is : {smallest_odd_el}")
'''

# Find the Second Largest Even Element

'''
n = [15, 22, 9, 40, 31, 18, 50, 28]

largest_even_num = None
second_largest = None

for el in n:
    if el % 2 == 0:
        if largest_even_num is None or el > largest_even_num:
            second_largest = largest_even_num
            largest_even_num = el
        elif second_largest is None or el > second_largest:
            second_largest = el

print(f"Second Largest Even number is : {second_largest}")
'''

# Find the Second Smallest Odd Element

'''
n = [12, 25, 8, 17, 31, 6, 45, 11]

smallest_odd_el = None
second_smallest = None

for el in n:
    if el % 2 != 0:
        if smallest_odd_el is None or el < smallest_odd_el:
            second_smallest = smallest_odd_el
            smallest_odd_el = el
        elif second_smallest is None or el < second_smallest:
            second_smallest = el

print(f"Second Smallest Odd number is : {second_smallest}")
'''

# Remove Duplicate Elements

'''
n = [10, 20, 10, 30, 20, 40, 30, 50]

new_list = []

for el in n:
    if el not in new_list:
        new_list.append(el)
print(new_list)
'''

# Find Missing Number

'''
n = [1, 2, 3, 4, 6, 7, 8, 9, 10]

for num in range(1, 11):
    if num not in n:
        print(f"Missing Number is : {num}")
'''

# Common Elements Without Duplicates

'''
list1 = [10, 20, 20, 30, 40, 50]
list2 = [20, 30, 30, 40, 60]

new_list = []

for el in list1:
    if el in list2:
        if el not in new_list:
            new_list.append(el)

print(f"Common Elements Without Duplicates is : {new_list}")
'''

# Find the elements that appear in both lists with the same frequency.

'''
list1 = [10, 20, 20, 30, 30, 30]
list2 = [20, 20, 30, 30, 40, 30]

frequency_list1 = {}
frequency_list2 = {}
new_list = []

for el in list1:
    if el in frequency_list1:
        frequency_list1[el] += 1
    else:
        frequency_list1[el] = 1

for el in list2:
    if el in frequency_list2:
        frequency_list2[el] += 1
    else:
        frequency_list2[el] = 1

for el in frequency_list1:
    if el in frequency_list2:
        if frequency_list1[el] == frequency_list2[el]:
            new_list.append(el)

print(f"List of common elements with same frequency : {new_list}")
'''

# Find the Leaders in a List(An element is called a leader if it is greater than all the elements to its right.)

'''
n = [16, 17, 4, 3, 5, 2]

leaders_list = []

for i in range(len(n)):
    is_leader = True
    for j in range(i + 1, len(n)):
        if n[i] <= n[j]:
            is_leader = False
            break
    if is_leader:
        leaders_list.append(n[i])
        
print(f"Leaders List is : {leaders_list}")
'''

# Find the Longest Consecutive Increasing Sequence

'''
n = [10, 12, 13, 5, 6, 7, 20, 21]

current_list = []
longest_list = []

for i in range(len(n) - 1):

    if n[i + 1] == n[i] + 1:

        if not current_list:
            current_list.append(n[i])

        current_list.append(n[i + 1])

    else:

        if len(current_list) > len(longest_list):
            longest_list = current_list.copy()

        current_list = []

if len(current_list) > len(longest_list):
    longest_list = current_list.copy()

print(f"Longest consecutive sequence : {longest_list}")
'''

# Find the Difference Between the Largest and Smallest Elements

'''
t = (10, 25, 5, 40, 30, 15)

largest_el = None
smallest_el = None

for el in t:
    if largest_el is None or el > largest_el:
        largest_el = el
    if smallest_el is None or el < smallest_el:
        smallest_el = el

difference = largest_el - smallest_el
print(f"Difference Between the Largest and Smallest Elements is : {difference}")
'''

# Find the Average of Tuple Elements

'''
t = (10, 20, 30, 40, 50)

sum_of_el = 0
count_el = 0

for el in t:
    sum_of_el += el
    count_el += 1

average = sum_of_el / count_el

print(f"Average of Tuple Elements is : {average}")
'''

# Count Even and Odd Elements

'''
t = (10, 15, 22, 33, 40, 51, 60)

count_even = 0
count_odd = 0

for el in t:
    if el % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

print(f"Count of even number is : {count_even}")
print(f"Count of odd number is : {count_odd}")
'''

# Find Elements Greater Than a Given Number

'''
t = (10, 25, 5, 40, 30, 15)

num = int(input("Enter any Number : "))

new_list = []

for el in t:
    if el > num:
       new_list.append(el)

print(f"Elements Greater than {num} are : {new_list}")
'''

# Find Elements Smaller Than a Given Number

'''
t = (10, 25, 5, 40, 30, 15)

num = int(input("Enter any Number : "))

new_list = []

for el in t:
    if el < num:
       new_list.append(el)

print(f"Elements Less than {num} are : {new_list}")
'''

# Remove Duplicate Elements

'''
t = (10, 20, 10, 30, 20, 40, 30, 50)

new_list = []

for el in t:
    if el not in new_list:
        new_list.append(el)

print(f"Unique elements are : {new_list}")
'''

# Find Common Elements Between Two Tuples

'''
t1 = (10, 20, 30, 40, 50)
t2 = (30, 40, 50, 60, 70)

new_list = []

for el in t1:
    if el in t2:
        new_list.append(el)

print(f"Common Elements Between Two Tuples are : {new_list}")
'''

# Merge Two Tuples Without Duplicates

'''
t1 = (10, 20, 30, 40)
t2 = (30, 40, 50, 60)

new_list = []

for el in t1:
    if el not in new_list:
        new_list.append(el)

for el in t2:
    if el not in new_list:
        new_list.append(el)

print(f"New Tuple is : {tuple(new_list)}")
'''

# Reverse a Tuple Without [::-1].

'''
t = (10, 20, 30, 40, 50)

new_tuple = ()

for el in t:
    new_tuple = (el,) + new_tuple

print(f"Reversed Tuple is : {new_tuple}")
'''

# Find First and Last Occurrence of an Element

'''
t = (10, 20, 30, 20, 40, 20, 50)

num = int(input("Enter any Number : "))

first_index = -1
last_index = -1

for i in range(len(t)):
    if t[i] == num:
        if first_index == -1:
            first_index = i
        last_index = i
if first_index == -1:
    print(f"{num} was not found in the tuple")
else:
    print(f"First occurence of {num} is : {first_index}")
    print(f"Last occurence of {num} is : {last_index}")
'''

# Find the Frequency of Each Element

'''
t = (10, 20, 10, 30, 20, 10, 40, 30)

frequency = {}

for el in t:
    if el in frequency:
        frequency[el] += 1
    else:
       frequency[el] = 1
print(frequency)
'''

# Find Elements That Occur Exactly Once

'''
t = (10, 20, 10, 30, 20, 40, 50, 30)

frequency = {}

for el in t:
    if el in frequency:
        frequency[el] += 1
    else:
       frequency[el] = 1

new_list = []

for el, count in frequency.items():
    if count == 1:
        new_list.append(el)

print(f"List of elements occur only once in the tuple : {new_list}")
'''

# Find the Most Frequent Element

'''
t = (10, 20, 10, 30, 20, 10, 40, 30)

frequency = {}

for el in t:
    if el in frequency:
        frequency[el] += 1
    else:
       frequency[el] = 1

most_count = 0
fre_el = None

for el, count in frequency.items():
    if count > most_count:
        most_count = count
        fre_el = el

print(f"Most frequent Element is : {fre_el}")
print(f"Frequency : {most_count}")
'''

# Find the Largest Even Element

'''
t = (15, 22, 9, 40, 31, 18, 50)

largest_even_num = None

for el in t:
    if el % 2 == 0:
        if largest_even_num is None or el > largest_even_num:
            largest_even_num = el

if largest_even_num is None:
    print("No Even Element Found")
else:
    print(f"Largest Even Element in the Tuple is : {largest_even_num}")
'''

# Find the Smallest Odd Element

'''
t = (12, 25, 8, 17, 31, 6, 45)

smallest_odd_el = None

for el in t:
    if el % 2 != 0:
        if smallest_odd_el is None or el < smallest_odd_el:
            smallest_odd_el = el

if smallest_odd_el is None:
    print("No Odd Element Found")
else:
    print(f"Smallest Odd Element is : {smallest_odd_el}")
'''

# Find the Second Largest Even Element

'''
t = (15, 22, 9, 40, 31, 18, 50, 50, 28)

largest_even = None
second_largest = None

for el in t:
    if el % 2 == 0:
        if largest_even is None or el > largest_even:
            second_largest = largest_even
            largest_even = el
        elif second_largest is None or el > second_largest:
            if el != largest_even:
                second_largest = el

if largest_even is None:
    print("No Even Element Found")
elif second_largest is None:
    print("No Second largest element Found")
else:
    print(f"Second Largest Even number is : {second_largest}")
'''

# Find the Second Smallest Odd Element

'''
t = (12, 25, 8, 17, 31, 6, 45, 11)

smallest_odd = None
second_smallest = None

for el in t:
    if el % 2 != 0:
        if smallest_odd is None or el < smallest_odd:
            second_smallest = smallest_odd
            smallest_odd = el
        elif second_smallest is None or el < second_smallest:
            if el != smallest_odd:
                second_smallest = el

if smallest_odd is None:
    print("No Odd Element Found")
elif second_smallest is None:
    print("No Second Smallest element Found")
else:
    print(f"Second Smallest odd number is : {second_smallest}")
'''

# Find the Missing Number

'''
t = (1, 2, 3, 4, 6, 7, 8, 9, 10)

missing_num = None

for i in range(1, 11):
    if i not in t:
        missing_num = i
        break

if missing_num is None:
    print("No missing number found")
else:
    print(f"Missing Number is : {missing_num}")
'''

# Find the Leaders in a Tuple

'''
t = (16, 17, 4, 3, 5, 2)

is_leader = True
leader_tuple = ()

for i in range(len(t)):
    is_leader = True
    for j in range(i+1, len(t)):
        if t[i] <= t[j]:
            is_leader = False
            break
    if is_leader:
        leader_tuple += (t[i],)
            
print(f"Leaders : {leader_tuple}")
'''
