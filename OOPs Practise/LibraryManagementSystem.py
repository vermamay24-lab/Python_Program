class Book:
    def __init__(self, book_name, author, price, quantity):
        self.book_name = book_name
        self.author = author
        self.price = price
        self.quantity = quantity

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book_name, author, price, quantity):
        found = False
        for book in self.books:
            if book.book_name == book_name:
                found = True
                break

        if found:
            print("Book already exists")
        else:
            self.books.append(Book(book_name, author, price, quantity))
            print("Book added successfully")

    def remove_book(self, book_name):
        found = False
        for book in self.books:
            if book.book_name == book_name:
                self.books.remove(book)
                print("Book removed successfully")
                found = True
                break

        if not found:
            print("Book not found")

    def search_book(self, book_name):
        found = False
        for book in self.books:
            if book.book_name == book_name:
                print("Book Name : ", book_name)
                print("Author : ", book.author)
                print("Price : ", book.price)
                print("Quantity : ", book.quantity)
                found = True
                break
        if not found:
            print("Book Not found")

    def display_books(self):
        counter = 1
        for book in self.books:
            print(f"{counter}. {book.book_name}")
            counter += 1

    def total_books(self):
        total = 0
        for book in self.books:
            total += book.quantity
        return f"{total} Books are available"

book1 = Book("Python Crash Course", "Eric Matthes", 650, 5)
book2 = Book("Clean Code", "Robert C. Martin", 850, 3)
book3 = Book("The Alchemist", "Paulo Coelho", 400, 7)
book4 = Book("Atomic Habits", "James Clear", 550, 6)
book5 = Book("Rich Dad Poor Dad", "Robert Kiyosaki", 450, 4)
book6 = Book("Deep Work", "Cal Newport", 500, 5)
book7 = Book("Think and Grow Rich", "Napoleon Hill", 350, 8)
book8 = Book("The Psychology of Money", "Morgan Housel", 600, 6)
book9 = Book("Head First Python", "Paul Barry", 750, 3)
book10 = Book("Artificial Intelligence", "Stuart Russell", 900, 2)

lib = Library()

lib.books.extend([
    book1, book2, book3, book4, book5,
    book6, book7, book8, book9, book10
])

while True:

    print("""
    === Library Management System ===
    1. Add Book
    2. Remove Book
    3. Search Book
    4. Display Books
    5. Total Books
    6. Exit
    """)

    choice = input("Enter your choice: ")
    if choice == "1":
        book_name = input("Enter Book Name: ")
        author = input("Enter Book Author: ")
        price = int(input("Enter Book Price: "))
        quantity = int(input("Enter Book Quantity: "))
        lib.add_book(book_name, author, price, quantity)

    elif choice == "2":
        book_name = input("Enter Book Name: ")
        lib.remove_book(book_name)

    elif choice == "3":
        book_name = input("Enter Book Name: ")
        lib.search_book(book_name)

    elif choice == "4":
        lib.display_books()

    elif choice == "5":
        print(lib.total_books())

    elif choice == "6":
        print("Thank you for using this application")
        break

    else:
        print("Invalid Choice")