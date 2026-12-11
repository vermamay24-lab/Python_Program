
class Product:
    def __init__(self, product_name, quantity, price):
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product_name, quantity, price):
        self.products.append(Product(product_name, quantity, price))

    def remove_product(self, product_name):
        found = False
        for product in self.products:
            if product.product_name == product_name:
                self.products.remove(product)
                found = True
        if not found:
            print("Product is not in the shopping cart.")

    def total_price(self):
        total_price = 0
        for product in self.products:
            price = product.price
            total_price = total_price + price * product.quantity
        return total_price

    def display_all_products(self):
        for product in self.products:
            print("Product Name : ", product.product_name),
            print("Quantity : ", product.quantity),
            print("Price : ", product.price)
            print()

sc = ShoppingCart()

while True:
    print("Shopping Cart System")

    print("1. Add Product")
    print("2. Remove Product")
    print("3. Total Price")
    print("4. Display All Products")
    print("5. Exit")

    choice = input("\nEnter Choice : ")
    if choice == "1":
        add_product = input("Enter Product Name You Want To Add : ")
        quantity = int(input("Enter Product Quantity : "))
        price = int(input("Enter Product Price : "))
        sc.add_product(add_product, quantity, price)
        print("Product added successfully")

    elif choice == "2":
        remove_product = input("Enter Product Name You Want To Remove: ")
        sc.remove_product(remove_product)

    elif choice == "3":
        print(sc.total_price())

    elif choice == "4":
        sc.display_all_products()

    elif choice == "5":
        print("Thank you for choosing our shopping cart.")
        break

    else:
        print("Invalid Choice")
