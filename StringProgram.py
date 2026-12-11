# Reverse a String (Without Slicing)
'''
text = 'python'

reverse_str = ""

for ch in text:
    reverse_str = ch + reverse_str
print(reverse_str)
'''

# Write a Python program to count the number of vowels in a string.
'''
text = "Programming"

count_vowels = 0

for ch in text:
    if ch in "aeiouAEIOU":
        count_vowels += 1
print(count_vowels)
'''

# Write a Python program to count the number of consonants in a string.
'''
text = "python123@"

count_consonants = 0

for ch in text:
    if ch.isalpha() and ch not in "aeiouAEIOU":
        count_consonants += 1
print(f"{count_consonants} consonants")
'''

# Count Alphabets, Digits, and Special Characters.
'''
text = "Python123@#"

count_alphabet = 0
count_digit = 0
count_special_char = 0

for ch in text:
    if ch.isalpha():
        count_alphabet += 1
    elif ch.isdigit():
        count_digit += 1
    else:
        count_special_char += 1

print(f"Alphabets = {count_alphabet}")
print(f"Digits = {count_digit}")
print(f"Special Characters = {count_special_char}")
'''


# Write a Python program to check whether a string is a Palindrome or not.
'''
text = input("Enter any text : ")

original = text
reverse_str = ""

for ch in text:
    reverse_str = ch + reverse_str

if original == reverse_str:
    print(f"{text} is palindrome")
else:
    print(f"{text} is not palindrome")
'''

# Write a Python program to find the length of a string without using the len() function.

'''
text = input("Enter any text : ")

count_len = 0

for ch in text:
    count_len += 1

print(f"Length of text is {count_len}")
'''

# Write a Python program to count the number of spaces in a string.

'''
text = "Python is easy to learn"

count_space = 0

for ch in text:
    if ch == " ":
        count_space += 1

print(count_space)
'''

# Write a Python program to print each character of a string on a separate line.

'''
text = "Python"

for ch in text:
    print(ch)
'''

# Write a Python program to print the ASCII value of each character in a string.

'''
text = "Python"

for ch in text:
    print(ord(ch))
'''

# Convert Lowercase to Uppercase (Without Using upper())

'''
text = "Python"
new_text = ""
for i in text:
    if i.isupper():
        new_text += i
    elif i.islower():
        new_text += (chr(ord(i)-32))

print(new_text)
'''

# Write a Python program to convert all uppercase letters to lowercase without using lower().

'''
text = "Hello World"

new_text = ""

for ch in text:
    if ch.isupper():
        new_text += chr(ord(ch)+32)
    else:
        new_text += ch

print(new_text)
'''

# Write a Python program to toggle the case of every alphabet:
'''
Toggle case means:-
    Uppercase → Lowercase
    Lowercase → Uppercase
    Digits → unchanged
    Special characters → unchanged
'''

'''
text = "Python123@"

new_text = ""

for ch in text:
    if ch.isalpha():
        if ch.isupper():
            new_text += chr(ord(ch)+32)
        elif ch.islower():
            new_text += chr(ord(ch)-32)
    else:
        new_text += ch

print(new_text)
'''

# Write a Python program to count the number of words in a string.
'''
text = "I am learning Python"

count_word = 0
is_word = False

for ch in text:
    if ch == " ":
        is_word = False
    else:  
        if is_word == False:
            count_word += 1   # I--> 1, a--> 2, am-->2 
        is_word = True

print(count_word)
'''

# Reverse the Words in a String.

'''
text = "I am learning Python"

word = ""
new_string = ""

for ch in text:
    if ch == " ":
        new_string = word + " " + new_string
        word = ""
    else:
        word += ch
new_string = word + " " + new_string   
print(new_string)
'''

# Write a Python program to remove duplicate characters from a string while
# keeping the first occurrence.

'''
text = "programming"

new_string = ""

for ch in text:
    if ch not in new_string:
        new_string += ch

print(new_string)
    
'''

# Write a program to find the character that appears most frequently in a string.

'''
text = "programming"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

max_count = 0
frequent_ch = ""

for ch, count in frequency.items():
    if count > max_count:
        max_count = count
        frequent_ch = ch
    
print({frequent_ch : max_count})
'''

# Write a program that:Takes a string and a character from the user, then counts how
# many times that character occurs in the string
'''
text = input("Enter any text: ")
character = input("Enter any character: ")

count = 0

for ch in text:
    if character == ch:
        count += 1

print(f"{character} occurs {count} times")
'''

# Write a program to find the first character that appears only once in a string.

'''
text = "programming"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

for ch in text:
    if frequency[ch] == 1:
        print(ch)
        break
'''

# Write a Python program to find the first character that appears more than
# once in a string.

'''
text = "programming"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

for ch in text:
    if frequency[ch] > 1:
        print(ch)
        break
'''

# Write a Python program to remove all spaces from a string without using replace().

'''
sentence = "Python is very easy"

new_string = ""

for ch in sentence:
    if ch != " ":
        new_string += ch

print(new_string)
'''

# Write a Python program to remove duplicate words from a sentence while keeping the
# first occurrence.

'''
sentence = "Python is easy and Python is powerful"

seen = []
new_string = ""

for word in sentence.split():
    if word not in seen:
        seen.append(word)
        new_string += word + " "

print(new_string.strip())
'''

# Write a Python program to count the number of words Without split()

'''
text = "Python   is   very   easy"

count_word = 0
is_word = False

for ch in text:
    if ch == " ":
        is_word = False
    else:
        if is_word == False:
            count_word += 1
        is_word = True

print(count_word)
'''

# Write a Python program to find the longest word in a sentence.

'''
sentence = "Python is easy and Python is powerful"

longest_word = ""

for word in sentence.split():
    if len(word) > len(longest_word):
        longest_word = word

print(longest_word)
'''

# Write a Python program to find the shortest word in a sentence.

'''
sentence = "Python is easy and Python is powerful"

words = sentence.split()

shortest_word = words[0]

for word in words:
    if len(word) < len(shortest_word):
        shortest_word = word

print(shortest_word)
'''

# Find the Longest and Shortest Word Together

'''
sentence = "Python is easy and Python is powerful"

words = sentence.split()

longest_word = ""
shortest_word = words[0]

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

    if len(word) < len(shortest_word):
        shortest_word = word

print(f"Longest word is : {longest_word}")
print(f"Shortest word is : {shortest_word}")
'''

# Write a Python program to reverse every word individually in a sentence.

'''
sentence = "Python is easy"

new_string = ""
reversed_word = ""
for word in sentence.split():
    
    reversed_word = ""
    
    for ch in word:
        reversed_word = ch + reversed_word
    new_string += reversed_word + " "

print(new_string)
'''

# Reverse the Order of Words

'''
sentence = "Python is easy"

new_string = ""

for word in sentence.split():
    new_string = word + " " + new_string

print(new_string.strip())
'''

# Write a Python program to check whether two strings are anagrams.

'''
text1 = "listen"
frequency1 = {}

for ch in text1.lower():
    if ch in frequency1:
        frequency1[ch] += 1
    else:
        frequency1[ch] = 1

text2 = "silent"
frequency2 = {}

for ch in text2.lower():
    if ch in frequency2:
        frequency2[ch] += 1
    else:
        frequency2[ch] = 1

if frequency1 == frequency2:
    print("Anagrams")
else:
    print("Not Anagrams")
'''

# Write a Python program to check whether a sentence is a palindrome.

'''
text = "Madam I'm Adam"

original = ""
reverse_text = ""

for ch in text.lower():
    if ch.isalpha():
        original += ch
        reverse_text = ch + reverse_text

print(reverse_text)

if original == reverse_text:
    print(f"{original} is a Palindrome")
else:
    print(f"{original} is not a Palindrome")
'''

# Write a Python program to count how many times each word appears in a sentence.

'''
text = "Python is easy and Python is powerful"

frequency = {}

for word in text.split():
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)
'''

# Write a Python program to find the most frequently occurring word in a sentence.

'''
text = "Python is easy and Python is powerful and Python is fun"

frequency = {}

for word in text.split():
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

max_count = 0
frequent_word = ""

for word, count in frequency.items():
    if count > max_count:
        max_count = count
        frequent_word = word

print(f"Most frequent word: {frequent_word}")
print(f"Frequency: {max_count}")
'''

# Write a Python program to remove all punctuation/special characters from a string,
'''
keeping:alphabets, digits, spaces
'''

'''
text = "Hello, World! Python@123."

new_string = ""

for ch in text:
    if ch == " " or ch.isalpha() or ch.isdigit():
        new_string += ch

print(new_string)
'''

# Write a Python program to count the number of vowels and consonants in a string

'''
text = "Python Programming"

vowels_count = 0
consonants_count = 0

for ch in text.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels_count += 1
        else:
            consonants_count += 1

print(f"Count of vowels in {text} is : {vowels_count}")
print(f"Count of consonants in {text} is : {consonants_count}")
'''

# Write a Python program to count separately:Uppercase letters, Lowercase letters, Digits, Special characters.

'''
text = "Python123@#"

uppercase_count = 0
lowercase_count = 0
digits_count = 0
special_char_count = 0

for ch in text:
    if ch.isalpha():
        if ch.isupper():
            uppercase_count += 1
        else:
            lowercase_count += 1
    elif ch.isdigit():
        digits_count += 1
    else:
        special_char_count += 1

print(f"Count of Uppercase letters in {text} is : {uppercase_count}")
print(f"Count of lowercase letters in {text} is : {lowercase_count}")
print(f"Count of digits in {text} is : {digits_count}")
print(f"Count of Special Characters in {text} is : {special_char_count}")
'''

# Write a program to find the Second Most Frequent Character in string.

'''
text = "aabbcccdddd"

frequency= {}

for ch in text.lower():
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

most_freq_count = 0
most_freq_ch = ""
second_most_freq_ch = ""
second_most_freq_count = 0

for ch, count in frequency.items():
    if count > most_freq_count:
        second_most_freq_count = most_freq_count
        second_most_freq_ch = most_freq_ch
        most_freq_count = count
        most_freq_ch = ch

print({most_freq_ch : most_freq_count})
if second_most_freq_count == 0:
    print(f"There is no second distinct frequency")
else:
    print({second_most_freq_ch : second_most_freq_count})
'''

# Write a Python program to find all characters that have the highest frequency in a string.

'''
text = "abbcc"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

max_count = 0

for ch, count in frequency.items():
    if count > max_count:
        max_count = count

for ch, count in frequency.items():
    if max_count == count:
        print({ch : count}) 
'''

# Write a Python program to find the first character in the original string that has the highest frequency.

'''
text = "aabcc"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

max_count = 0
frequent_ch = ""

for ch, count in frequency.items():
    if count > max_count:
        max_count = count
        frequent_ch = ch

print(f"Most frequent character: {frequent_ch}")
print(f"Frequency: {max_count}")
'''

# Find the Last Character With the Highest Frequency

'''
text = "aabcc"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print(frequency)

max_count = 0


for ch, count in frequency.items():
    if count > max_count:
        max_count = count

last_high_freq_char = ""
last_high_freq_count = 0

for ch, count in frequency.items():
    if max_count == count:
        last_high_freq_count = max_count
        last_high_freq_char = ch
        
print({last_high_freq_char : last_high_freq_count})
'''

# Write a Python program to remove duplicate characters from a string while preserving the first occurrence order.

'''
text = "programming"

new_string = ""

for ch in text:
    if ch not in new_string:
        new_string += ch

print(new_string)
'''

# Write a Python program to find the first character that appears only once in a string.

'''
text = "abbcdd"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print(frequency)

first_non_repeat_ch = ""

for ch, count in frequency.items():
    if count == 1:
       first_non_repeat_ch = ch
       break

print(f"First non-repeating character is : {first_non_repeat_ch}")
'''

# Write a Python program to find the first character that appears more than once in a string.

'''
text = "abcdefgab"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print(frequency)

first_repeat_ch = ""

for ch, count in frequency.items():
    if count > 1:
        first_repeat_ch = ch
        break

print(f"First repeating character is : {first_repeat_ch}")
'''

# Write the code for the first character that actually repeats while scanning the string

'''
text = "abcdefgab"

seen = []
first_repeat_ch = ''

for ch in text:
    if ch in seen:
        first_repeat_ch = ch
        break
    else:
        seen.append(ch)

print(f"First repeating character is : {first_repeat_ch}")
'''

# Write a Python program to check whether every character in a string appears only once.

'''
text = "abcde"

original = text
frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

new_string = ""

for ch in frequency:
        new_string += ch

if original == new_string:
    print("All characters are unique")
else:
    print("Characters are not unique")
'''

# Write a Python program to remove duplicate words from a sentence while preserving the original order.

'''
sentence = "Python is easy and Python is powerful and Python is easy"

new_string = ""

for word in sentence.split():
    if word not in new_string:
        new_string += word + " "
        
print(new_string)
'''

# Write a Python program to find the longest word in a sentence without using split().

'''
sentence = "Python is very powerful"

current_word = ""
longest_word = ""

for ch in sentence:
    if ch == " ":
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""
    else:
        current_word += ch
if len(current_word) > len(longest_word):
    longest_word = current_word

print(longest_word)
'''

# Write a Python program to count the number of words in a sentence without using split().

'''
text = "Python   is   very   easy"

count_word = 0
is_word = False

for ch in text:
    if ch == " ":
        is_word = False
    else:
        if is_word == False:
            count_word += 1
        is_word = True
        
print(count_word)
'''

# Write a Python program to find the first character in the original string that has the highest frequency.

'''
text = "aabcc"

frequency = {}

for ch in text:
    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

count_highest_freq = 0
highest_freq_char = ""

for ch, count in frequency.items():
    if count > count_highest_freq:
        count_highest_freq = count
        highest_freq_char = ch   

print({highest_freq_char : count_highest_freq})
'''

# Write a Python program to check whether one string is a rotation of another string.

'''
text1 = "abcd"
text2 = "cdaberf"

if len(text1) == len(text2) and text2 in text1+text1:
    print('rotation')
else:
    print('not rotation')
'''

# Write a Python program to find all the characters that are present in both strings.

'''
text1 = "aabbcc"
text2 = "bbccdd"

common_char = ""

for ch1 in text1:
    for ch2 in text2:
        if ch1 == ch2:
            if ch1 not in common_char:
                common_char += ch1

print(common_char)
'''

# Find Characters Present in One String but Not the Other

'''
text1 = "abcdef"
text2 = "cdefgh"

difference_char = ""

for ch1 in text1:
    if ch1 not in text2:
        if ch1 not in difference_char:
            difference_char += ch1

print(difference_char)
'''

# Write a Python program to find the first non-repeating word in a sentence.

'''
sentence = "Python is easy  and Python is powerful and easy"

frequency = {}

for word in sentence.split():
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

for word, count in frequency.items():
    if count == 1:
        print(word)
        break
'''

















