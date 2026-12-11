# Create a set containing only the unique elements.

'''
numbers = [10, 20, 10, 30, 20, 40, 30, 50]
print(set(numbers))
'''

# Add an Element to a Set

'''
s = {10, 20, 30, 40}
s.add(50)
print(s)
'''

# Add Multiple Elements

'''
s = {10, 20, 30}

s.update([40,50,60])
print(s)
'''

# Remove an Element

'''
s = {10, 20, 30, 40, 50}

s.discard(30)
print(s)
'''

# Remove an Element Safely

'''
s = {10, 20, 30, 40, 50}

el = int(input("Enter any element : "))
if el in s:
    s.remove(el)
    print(s)
else:
    print(f"Element {el} not found in the set")
'''

# Ask the user to enter an element and check whether it exists in the set.

'''
s = {10, 20, 30, 40, 50}

el = int(input("Enter any element : "))
if el in s:
    print(f"{el} exist in the set")
else:
    print(f"{el} does not exist in the set")
'''

# Find the Length of a Set Without len()

'''
s = {10, 20, 30, 40, 50}

count = 0
for el in s:
    count += 1
print(f"Length of Set is : {count}")
'''

# Find the Largest Element Without max()

'''
s = {25, 10, 45, 30, 15}

largest_el = None

for el in s:
    if largest_el is None or el > largest_el:
        largest_el = el
        
if largest_el is None:
    print("Set is empty")
else:
    print(f"Largest Element in the Set is : {largest_el}")
'''

# Find the Smallest Element Without min()

'''
s = {25, 10, 45, 30, 15}

smallest_el = None

for el in s:
    if smallest_el is None or el < smallest_el:
        smallest_el = el

if smallest_el is None:
    print("Set is empty")
else:
    print(f"Smallest Element in the Set is : {smallest_el}")
'''

# Find Even and Odd Elements

'''
s = {10, 15, 22, 33, 40, 51, 60}

even_el = set()
odd_el = set()

for el in s:
    if el % 2 == 0:
        even_el.add(el)
    else:
        odd_el.add(el)

if len(s) == 0:
    print("Set is empty")
else:
    print(f"Even Element in the set is : {even_el}")
    print(f"Odd Element in the set is : {odd_el}")
'''

# Find Common Elements Between Two Sets

'''
s1 = {10, 20, 30, 40, 50}
s2 = {30, 40, 50, 60, 70}

common_el = set()

for el in s1:
    if el in s2:
        common_el.add(el)

print(f"Common Elements Between Two Sets are : {common_el}")
'''

# Find Union of Two Sets Without union()(elements from both sets without duplicates.)

'''
s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}

new_set = set()

for el in s1:
    new_set.add(el)

for el in s2:
    new_set.add(el)

print(f"Union of Two Sets are : {new_set}")
'''

# Find Difference Between Two Sets Without

'''
s1 = {10, 20, 30, 40, 50}
s2 = {30, 40, 50, 60, 70}

difference_el = set()

for el in s1:
    if el not in s2:
        difference_el.add(el)

print(f"Difference Between Two Sets are : {difference_el}")
'''

# Find Elements in s2 but NOT in s1

'''
s1 = {10, 20, 30, 40, 50}
s2 = {30, 40, 50, 60, 70}

difference_el = set()

for el in s2:
    if el not in s1:
        difference_el.add(el)

print(f"Difference Between Two Sets are : {difference_el}")
'''

# Find Symmetric Difference Without symmetric_difference()
'''    
s1 = {10, 20, 30, 40, 50}
s2 = {30, 40, 50, 60, 70}

new_set= set()

for el in s1:
    if el not in s2:
        new_set.add(el)

for el in s2:
    if el not in s1:
        new_set.add(el)

print(f"Symmetric Difference : {new_set}")
'''

# Check if One Set is a Subset of Another

'''
s1 = {10, 20, 30}
s2 = {10, 20, 30, 40, 50}

is_subset = True

for el in s1:
    if el not in s2:
        is_subset = False
        break

if is_subset:
    print("s1 is a subset of s2")
else:
    print("s1 is not a subset of s2")
'''

# Check if One Set is a Superset of Another(Check whether every element of s2 exists in s1.)

'''
s1 = {10, 20, 30, 40, 50}
s2 = {20, 30, 40}

is_superset = True

for el in s2:
    if el not in s1:
        is_superset = False
        break

if is_superset == True:
    print("s1 is a Superset of s2")
else:
    print("s1 is not a Superset of s2")
'''

# Check if Two Sets Are Disjoint(Check whether the two sets have no common elements.)

'''
s1 = {10, 20, 30}
s2 = {40, 50, 60}

is_disjoint = True

for el in s1:
    if el in s2:
        is_disjoint = False
        break

if is_disjoint == True:
    print("s1 and s2 are disjoint")
else:
    print("s1 and s2 are not disjoint")
'''

# Remove all even elements from the set.

'''
s = {10, 15, 22, 33, 40, 51, 60}

remove_set = set()

for el in s:
    if el % 2 == 0:
        remove_set.add(el)

for el in remove_set:
    s.remove(el)
print(s)
'''

# Remove All Odd Elements from the Set

'''
s = {10, 15, 22, 33, 40, 51, 60}

remove_set = set()

for el in s:
    if el % 2 != 0:
        remove_set.add(el)

for el in remove_set:
    s.remove(el)
print(s)
'''

# Count Even and Odd Elements

'''
s = {10, 15, 22, 33, 40, 51, 60}

count_even = 0
count_odd = 0

for el in s:
    if el % 2 == 0:
        count_even += 1
    else:
        count_odd += 1

print(f"count of even number is : {count_even}")
print(f"count of odd number is : {count_odd}")
'''

# Find Common Elements Without Duplicates

'''
s1 = {10, 20, 20, 30, 40}
s2 = {20, 30, 30, 50, 60}

common_el = set()

for el in s1:
    if el in s2:
        common_el.add(el)

print(f"Common Elements Without Duplicates are : {common_el}")
'''

# Find Elements Present in Exactly One Set
# (elements that are present in exactly one of the two sets.)

'''
s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}

difference = set()

for el in s1:
    if el not in s2:
        difference.add(el)

for el in s2:
    if el not in s1:
        difference.add(el)

print(difference)
'''

# Find the Largest Even Element without using max() or sorted().

'''
s = {15, 22, 9, 40, 31, 18, 50}

largest_even = None

for el in s:
    if el % 2 == 0:
        if largest_even is None or el > largest_even:
            largest_even = el

if largest_even is None:
    print("Even element is not found")
else:
    print(f"Largest Even Element is : {largest_even}")
'''

# Find the Smallest Odd Element without using min() or sorted().

'''
s = {12, 25, 8, 17, 31, 6, 45}

smallest_odd = None

for el in s:
    if el % 2 != 0:
        if smallest_odd is None or el < smallest_odd:
            smallest_odd = el

if smallest_odd is None:
    print("Smallest odd element is not found")
else:
    print(f"smallest odd Element is : {smallest_odd}")
'''

# Find the second largest element without using max() and sorted().

'''
s = {10, 25, 5, 40, 30}

largest_el = None
second_largest = None

for el in s:
    if largest_el is None or el > largest_el:
        second_largest = largest_el
        largest_el = el

    elif second_largest is None or el > second_largest:
        second_largest = el

if second_largest is None:
    print("Second largest element not found")
else:
    print(f"Second largest element in the Set is : {second_largest}")
'''

# Find the second smallest distinct element without using min() and sorted().

'''
s = {10, 25, 5, 40, 30}

smallest_el = None
second_smallest = None

for el in s:
    if smallest_el is None or el < smallest_el:
        second_smallest = smallest_el
        smallest_el = el

    elif second_smallest is None or el < second_smallest:
        second_smallest = el

if second_smallest is None:
    print("Second Smallest element not found")
else:
    print(f"Second Smallest element in the Set is : {second_smallest}")
'''

# Find the second largest distinct even element.

'''
s = {15, 22, 9, 40, 31, 18, 50, 28}

largest_even = None
second_largest = None

for el in s:
    if el % 2 == 0:
        if largest_even is None or el > largest_even:
            second_largest = largest_even
            largest_even = el

        elif second_largest is None or el > second_largest:
            second_largest = el

if second_largest is None:
    print("Second largest Even element not found")
else:
    print(f"Second largest Even element in the Set is : {second_largest}")
'''

# Find the second smallest distinct odd element.

'''
s = {12, 25, 8, 17, 31, 6, 45, 11}

smallest_odd = None
second_smallest = None

for el in s:
    if el % 2 != 0:
        if smallest_odd is None or el < smallest_odd:
            second_smallest = smallest_odd
            smallest_odd = el

        elif second_smallest is None or el < second_smallest:
            second_smallest = el

if second_smallest is None:
    print("Second Smallest Odd element not found")
else:
    print(f"Second Smallest Odd element in the Set is : {second_smallest}")
'''

# Find the Difference Between Largest and Smallest Elements.

'''
s = {10, 25, 5, 40, 30, 15}

largest_el = None
smallest_el = None

for el in s:
    if largest_el is None or el > largest_el:
        largest_el = el

    if smallest_el is None or el < smallest_el:
        smallest_el = el

if largest_el is None:
    print("Set is Empty")
else:
    difference = largest_el - smallest_el
    print(f"Difference Between Largest and Smallest Elements is : {difference}")
'''

# Find the average of all elements in the set.

'''
s = {10, 20, 30, 40, 50}

sum_of_el = 0

for el in s:
    sum_of_el += el

if len(s) == 0:
    print("Set is Empty")
else:
    print(f"Average : {sum_of_el / len(s)}")
'''

# Find Elements Greater Than a Given Number

'''
s = {10, 25, 5, 40, 30, 15}

n = int(input("Enter any number : "))

new_set = set()

for el in s:
    if el > n:
        new_set.add(el)

print(f"Elements Greater than {n} are : {new_set}")
'''

# Find Elements Smaller Than a Given Number

'''
s = {10, 25, 5, 40, 30, 15}

n = int(input("Enter any number : "))

new_set = set()

for el in s:
    if el < n:
        new_set.add(el)

if len(s) == 0:
    print("Set is Empty")
    
elif len(new_set) == 0:
    print(f"No elements are smaller than {n}")
    
else:
    print(f"Elements Smaller than {n} are : {new_set}")
'''

# Remove Elements Greater Than a Given Number

'''
s = {10, 25, 5, 40, 30, 15}

n = int(input("Enter any number : "))

new_set = set()

for el in s:
    if el > n:
        new_set.add(el)

for el in new_set:
    s.remove(el)

if len(s) == 0:
    print("Set is Empty")
    
elif len(new_set) == 0:
    print(f"No Greater elements found than {n}")

else:
    print(f"Update Set is : {s}")
'''

# Remove Elements Smaller Than a Given Number

'''
s = {10, 25, 5, 40, 30, 15}

n = int(input("Enter any number : "))

new_set = set()

for el in s:
    if el < n:
        new_set.add(el)

for el in new_set:
    s.remove(el)

if len(s) == 0:
    print("Set is Empty")
    
elif len(new_set) == 0:
    print(f"No Smaller elements found than {n}")

else:
    print(f"Update Set is : {s}")
'''

# Find the First Element Greater Than a Given Number

'''
s = {10, 20, 30, 40, 50, 60}

n = int(input("Enter any number : "))

greater_el = None

for el in s:
    if el > n:
        greater_el = el
        break

if len(s) == 0:
    print("Set is Empty")
    
elif greater_el is None:
    print(f"No greater element is found than {n}")
    
else:
    print(f"First Element Greater Than {n} is : {greater_el}")
'''

# Find the Smallest Element Greater Than a Given Number

'''
s = {10, 20, 30, 40, 50, 60}

n = int(input("Enter any number : "))

smaller_el = None

for el in s:
    if el > n:
        if smaller_el is None or el < smaller_el:
            smaller_el = el
    
if len(s) == 0:
    print("Set is Empty")
    
elif smaller_el is None:
    print(f"No Greater Element is found than {n}")
    
else:
    print(f"First Smaller Element Greater than {n} is : {smaller_el}")
'''

# Find the Largest Element Smaller Than a Given Number

'''
s = {10, 20, 30, 40, 50, 60}

n = int(input("Enter any number : "))

largest_smaller = None

for el in s:
    if el < n:
        if largest_smaller is None or el > largest_smaller:
            largest_smaller = el

if len(s) == 0:
    print("Set is Empty")

elif largest_smaller is None:
    print(f"No Smaller Element is found than {n}")

else:
    print(f"Largest Element Smaller than {n} is : {largest_smaller}")
'''

# Find the Closest Element to a Given Number

'''
s = {10, 20, 30, 40, 50}

n = int(input("Enter any number : "))

closest_diff = None
closest_el = None

for el in s:
    if el >= n:
        difference = el - n
    else:
        difference = n - el

    if closest_diff is None or difference < closest_diff:
        closest_diff = difference
        closest_el = el

if len(s) == 0:
    print("Set is Empty")

elif closest_el is None:
    print(f"No Closest Element is found")

else:
    print(f"Closest Element is : {closest_el}")
'''

# Find Elements Common to All Three Sets

'''
s1 = {10, 20, 30, 40, 50}
s2 = {20, 30, 40, 60}
s3 = {30, 40, 70, 80}

new_set = set()

for el in s1:
    if el in s2:
        if el in s3:
            new_set.add(el)
if len(s1)==0 or len(s2)==0 or len(s3)==0:
    print("From s1, s2, s3 one set is Empty, so no common element is there")

elif len(new_set) == 0:
    print("No Common Element is found")
    
else:
    print(f"Common Elements in the s1, s2 and s3 is : {new_set}")
'''
