
#### Methods / Functions() of File Handling:-
'''
1. os.getcwd()            → Get current directory
2. os.chdir()             → Change directory
3. os.listdir()           → List files/folders
4. os.mkdir()             → Create one folder
5. os.makedirs()          → Create nested folders
6. os.rmdir()             → Delete empty folder
7. os.remove()            → Delete file
8. os.rename()            → Rename file/folder
9. os.replace()           → Replace destination with source
10. os.stat()	          → Gets detailed file/directory information
11. os.path.getsize()	  → Gets file size in bytes
12. os.path.getmtime()	  → Gets last modification time
13. os.path.getatime()	  → Gets last access time
14. os.path.getctime()	  → Gets creation/status-change time
15. os.removedirs()	      → Remove nested empty directories
16. os.walk()	          → Traverse directory tree
17. os.scandir()    	  → Get directory entries with information
18. os.path.join()	      → Join path components
19.os.path.abspath()	  → Get absolute path
20. os.path.basename()	  → Get last part of path
21. os.path.dirname()	  → Get directory part
22. os.path.split()	      → Split directory and filename
23. os.path.splitext()	  → Split filename and extension
24. os.path.normpath()	  → Normalize/clean path
25. os.path.relpath()	  → Get relative path
26. os.path.realpath()	  → Get canonical/real path
27. os.path.commonpath()  → Find common path
28. os.path.exists()	  → Check whether path exists
29. os.path.isfile()	  → Check whether path is a file
30. os.path.isdir()	      → Check whether path is a directory
'''

### Get Current Working Directory

'''
import os
current_path = os.getcwd()
print(current_path)
'''

### Change Current Directory

'''
import os
print(os.getcwd())
os.chdir("D:\\Ashok IT\\Lab Practise\\new")
print(os.getcwd())
'''

### List All Files and Folders in Current Directory

'''
import os
items = os.listdir("D:\\Ashok IT\\Lab Assignments")
print(items)
os.chdir("D:\\Ashok IT\\Lab Assignments")
print(os.getcwd())
'''

### How to Create a New Folder

'''
import os
os.mkdir("TestFolder")
print("Folder created succesfully!")
print(os.listdir())
'''

### Create Nested Folders

'''
import os
os.makedirs("Python/projects/fileHandling/osmodule", exist_ok=True)
print("Directory created successfully!")
'''

# exist_ok=True → don't give an error if the directories already exist

### How to Delete a Empty Folder
# Remove ONE empty directory

'''
import os
os.rmdir('new')
print('File deleted successfully!')
'''

# Empty folder     → ✅ os.rmdir() works
# Folder with file → ❌ os.rmdir() doesn't work

# Delete a Nested Empty Folder
# # os.rmdir()   → Deletes an EMPTY FOLDER
# Remove ONE empty directory
# It doesn't automatically remove new and Python. Only folder will be removed.

'''
import os
os.rmdir('new/python/folder')
print('File deleted successfully!')
'''

# Task Create folder and remove it in a Program.

'''
import os
os.mkdir("DeleteMe")
print("Folder created successfully!")
os.rmdir("DeleteMe")
print("Folder deleted successfully!")
'''

### How to Delete a File

# os.rmdir()   → Deletes an EMPTY FOLDER
# os.remove()  → Deletes a FILE

'''
import os
print(os.getcwd())
os.chdir('D:\\Ashok IT\\Lab Practise\\PythonPractise')
print(os.getcwd())
os.remove('sample.py')
print("File Removed successfully!")
print(os.getcwd())
'''

# Task Create file and remove it in a Program.

'''
import os
with open('delete.txt', 'w') as file:
    file.write("File deleted successfully!")

os.remove('delete.txt')
print("File removed successfully!")
'''

### Rename a File or Folder
# os.rename() is used to change the name of a file or directory.
# Old file/folder must be exists if not then FileNotFound Error raised.
'''
It takes two arguments:
    old_name → existing file/folder name
    new_name → new name you want
'''

'''
import os
os.rename('Python', 'PythonPractise')
print("Rename Directory / Folder Successfully!")
'''

'''
import os
with open('old.txt', 'w') as file:
    file.write("Old file is created!")
print("File created successfully!")
os.rename('old.txt', 'new.txt')
print("File Renamed Successfully!")
'''

### Replace a file or Directory
# os.replace() is used to rename/move a file or directory, and importantly, if the destination
# already exists, it is intended to replace that destination.
'''
It takes two arguments:
    source → existing file/folder
    destination → new location/name
'''
# It change the location if you want to change(By using path as arguments)
# Example :-
'''
import os

os.replace(
    r"D:\\Ashok IT\\Lab Practise\\new.txt",
    r"D:\\Ashok IT\\Lab Practise\\pythonPractise\\new.txt"
)
'''

# os.replace() is destructive to the existing destination when it replaces it.
# Because when new.txt replace old.txt file, the data of new file will be 
# replaced with old file data
# data of new file :- Hello from old file

'''
import os
with open('old.txt', 'w') as file:
    file.write("Hello from old file")

with open('new.txt', 'w') as file:
    file.write("Hello from new file")

os.replace('old.txt', 'new.txt')
print("File replaced successfully!")
'''

### os.stat()

#os.stat() is used to get detailed information about a file or directory.
#Think of it like asking Python: "Give me information about this file."

'''st_size  → How big?
st_atime → Accessed when?
st_mtime → Modified when?
st_ctime → Created/metadata changed when?'''

'''
import os
info = os.stat('demo.txt')

print(f"File Size :- {info.st_size}")
print(f"Modified Time :- {info.st_mtime}")
print(f"Access Time :- {info.st_atime}")
print(f"Creation Time :- {info.st_ctime}")
'''

### os.path.getsize()

# os.path.getsize() is used to find the size of a file in bytes.
# "How much space does this file occupy?"
# Difference between os.stat() and os.path.getsize():
    # os.stat() :- Gives lots of information:
    # os.path.getsize() :- Gives only the file size:

'''
import os
file_size = os.path.getsize('demo.txt')
print(f"File size : {file_size} bytes")
'''

### os.path.getmtime()

# It returns the last modification time of a file or directory.
'''Difference between getmtime() and getatime():
    getmtime() ---> Last modified time
    getatime() ---> Last accessed time'''

# getmtime() → When was the file last modified?
# fromtimestamp() → Convert timestamp to readable date/time

'''
import os
from datetime import datetime
modification_time = os.path.getmtime('demo.txt')
print(f"Last Modified Time : {datetime.fromtimestamp(modification_time)}")
'''

### os.path.getatime()

# It returns the last access time of a file or directory.
'''getatime() ---> Last accessed time'''
'''mtime → When was it changed?
   atime → When was it accessed?'''

'''
import os
from datetime import datetime
access_time = os.path.getatime('demo.txt')
readable_form = datetime.fromtimestamp(access_time)
print(f"Access time : {readable_form}")
'''

### os.path.getctime()

# It returns a timestamp associated with the file's creation/status-change time, depending on the operating system.

'''
import os
from datetime import datetime
creation_time = os.path.getctime('demo.txt')
readable_form = datetime.fromtimestamp(creation_time)
print(f"Creation time : {readable_form}")
'''

### os.removedirs()

# os.removedirs() is used to remove a directory and its empty parent directories.
'''os.makedirs()  → Create nested directories
   os.removedirs() → Remove nested empty directories'''
# os.removedirs() only removes empty directories.

'''
import os
os.makedirs("Test/Python/OS")
print("Folder created successfully!")
os.removedirs("Test/Python/OS")
print("Folder removed successfully!")
'''

### os.walk()

# Go through this folder, then go inside every subfolder and show me what's there.
# os.walk() gives you three values on each iteration: 1) root 2) directories 3) files
'''root :- The current directory path being visited.
   directories :- A list of subdirectories inside the current root.
   files:- A list of files inside the current root'''
# You normally use it with a for loop: for root, directories, files in os.walk("Project"):
# You don't normally do: print(os.walk("Project"))
# Because os.walk() returns an iterator

'''
import os
for root, directories, files in os.walk("D:\\Ashok IT\\PycharmProjects"):
    print(root)
    print(directories)
    print(files)
'''

### os.scandir()

'''os.listdir() → What files/folders are here?
   os.scandir() → What files/folders are here, and what type are they?'''
# os.listdir() vs os.scandir()
'''os.listdir() return list of files and folder/directories.
   os.scandir() It gives you DirEntry objects, which can provide name, path, file/folder type, and metadata.'''

'''
import os
for entry in os.scandir('PythonPractise'):
    if entry.is_file():
        print(entry.name, entry.stat().st_size, "bytes")
        print(f"File :- {entry}")
    if entry.is_dir():
        print(f"Folder :- {entry}")
'''

### os.path.join()

# os.path.join() is used to combine multiple parts of a path into one proper path

'''
folder = "D:\\Python"
subfolder = "Projects"
file = "demo.txt"

import os
path = os.path.join(folder, subfolder, file)
print(path)
'''

### os.path.abspath()

# It is used to convert a path into its absolute (complete) path.
# Think: "Give me the complete location of this file/folder."
# abspath() doesn't check whether the file exists.Even if file not exist it will return absolute path

'''
import os
filename = 'demo.txt'
absolute_path = os.path.abspath(filename)
print(absolute_path)
'''

### os.path.basename()

# basename() is used to extract the final part (name) from a path
# Think: "Give me the file or folder name from this path."
# So basename() doesn't necessarily mean "file name"; it means the last component of the path.
# basename() doesn't check whether the file or folder exists.

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt"
print(os.path.basename(path))
'''

### os.path.dirname()

# dirname() is used to extract the directory portion of a path.
# Think: "Give me the folder/location part of this path."
# Just like basename(), dirname() works with the path string.It doesn't check whether the path exists

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt"
print(os.path.dirname(path))
print(os.path.basename(path))
'''

### os.path.split()
'''
dirname()  → Directory only
basename() → Last part only
split()    → Both as a tuple
'''
# os.path.split() is used to split a path into two parts: 1) Directory part 2) Final file/folder name.
# Think: split() = dirname() + basename()
# os.path.split() doesn't physically split or change anything on your computer.
# It only processes the path string and returns two parts.

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt"
directory, file = os.path.split(path)
print("Directory : ", directory)
print("File : ", file)
'''

### os.path.splitext()

'''
os.path.split()      →   Directory + filename
os.path.splitext()   →   Filename + extension
'''
# splitext() means Split Extension. 1) File name, 2) File extension
# It returns a tuple: (root, extension)
# Notice that filename contains the whole path without the extension, not just demo.
# The extension includes the dot: .txt, .csv, .py, .jpg

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt"
directory, file = os.path.split(path)
print("Directory : ", directory)
print("File : ", file)
filename, extension = os.path.splitext(file)
print("File name : ", filename)
print("Extension : ", extension)
'''

### os.path.normpath() (Normalize Path).

# It cleans up a path by removing unnecessary parts such as:
'''. → current directory
   .. → parent directory
   Repeated path separators'''
# Think: "Give me a cleaner, normalized version of this path."
# normpath() doesn't check whether the path actually exists.

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\Projects\\..\\demo.txt"
print(os.path.normpath(path))
'''

### os.path.relpath()

# It returns the path of a file/directory relative to another directory.
# Think: "From where I am, how do I reach this file/folder?"
# abspath() → Complete path
# relpath() → Path relative to a starting point
# relpath() does not move files and does not change directories.

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt"
start = "D:\\Ashok IT\\Lab Practise"
print(os.path.relpath(path, start))
'''

### os.path.realpath()

# realpath() returns the complete/real path of a file or directory.
# realpath() does not mean "check whether the file exists."

'''
import os
path = "D:\\Ashok IT\\Lab Practise\\Python\\Projects\\..\\demo.txt"
print(os.path.realpath(path))
'''

### os.path.commonpath()

# commonpath() finds the common directory/path shared by multiple paths.
# Think: "What is the common starting path between these paths?"

'''
import os
paths = [
    "D:\\Ashok IT\\Lab Practise\\Python\\demo.txt",
    "D:\\Ashok IT\\Lab Practise\\Python\\data.txt",
    "D:\\Ashok IT\\Lab Practise\\Python\\test.txt"
]
print(os.path.commonpath(paths))
'''

### os.path.exists()

# os.path.exists() is used to check whether a file or directory exists at a given path
# It returns: True  → Path exists, False → Path doesn't exist
'''exists() → Does it exist?
   isfile() → Is it a file?
   isdir()  → Is it a directory?'''

'''
import os
if os.path.exists('demo.txt'):
    print("File Exists")
else:
    print("File does not exists")
'''

### os.path.isfile()

# os.path.isfile() checks whether a given path exists and is a file.
# It returns: True  → It is a file, False → It is not a file
# if the file doesn't exist it will return False.
# if the path is a folder it will return False.

'''
import os
if os.path.isfile('demo.txt'):
    print("It is a file")
else:
    print("It is not a file")
'''

### os.path.isdir()

# os.path.isdir() is used to check whether a given path exists and is a directory/folder.
# It returns: True  → It is a folder, False → It is not a folder
# if the folder doesn't exist it will return False.
# if the path is a file it will return False.

'''
import os
if os.path.isdir('PythonPractise'):
    print("It is a folder")
else:
    print("It is not a folder")
'''

# Create and Write to a File

'''
data = ['Hello\n', 'from\n', 'data\n']
with open('demo.txt', 'w') as write_file:
    write_file.writelines(data)
    print("File created succesfully!")
'''

# Read a File and Display Its Content

'''
with open('demo.txt', 'r') as read_file:
    data = read_file.read()
    print(data)
'''

# Read File Line by Line

'''
with open('demo.txt', 'r') as read_file:
    data = read_file.readlines()
    for line in data:
        print(line.strip())
'''

# Count Number of Lines in a File

'''
with open('demo.txt', 'r') as read_file:
    data = read_file.readlines()
    print(len(data))
'''

# Append a Line to Existing File

'''
with open('demo.txt', 'a') as write_file:
    write_file.write("File")
    print("Data Append succesfully!")
'''

# Copy Contents from One File to Another file

'''
with open("demo.txt", "r") as source:
    data = source.read()

with open("demo1.txt", "w") as destination:
    destination.write(data)

print("Copy Contents from One File to Another file")
'''

# Count Words in a File

'''
with open('demo.txt', 'r') as read_file:
      data = read_file.read()
      print(len(data.split()))
'''

# Write List of Items to File using writelines()

'''
data = ['Hello\n', 'from\n', 'data\n']
with open('demo.txt', 'w') as write_file:
    write_file.writelines(data)
    print("File created succesfully!")
'''

# Find Specific Word in a File

'''
unique_word = input("Enter any word Which you want to find in file : ")

with open('demo.txt', 'r') as read_file:
    data = read_file.read()
    found = False
    if unique_word in data:
        found = True
    else:
        found = False

if found:
    print("word found")
else:
    print("Word not found")
'''

# How to find the File Pointer Position and how to move the file pointer position?

'''
with open('demo.txt', 'r') as f:
    print(f.tell())
    print(f.read(3))
    print(f.tell())
    f.seek(0, 2)
    print(f.tell())
    f.seek(0, 0)
    print(f.tell())
    print(f.read(5))
    f.seek(0, 1)
    print(f.tell())
'''
