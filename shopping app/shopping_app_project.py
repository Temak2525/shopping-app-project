import datetime

# ----------------------------
# PRODUCT CLASS
# ----------------------------
class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.last_updated = datetime.datetime.now()

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
        self.last_updated = datetime.datetime.now()

    def __str__(self):
        return f"ID: {self.id} | {self.name} | ${self.price} | Qty: {self.quantity} | Updated: {self.last_updated}"


# ----------------------------
# INVENTORY
# ----------------------------
class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print("product added.")

    def remove_product(self, id):
        for p in self.products:
            if p.id == id:
                self.products.remove(p)
                print("product removed.")
                return
        print("product not found.")

    def find_product(self, id):
        for p in self.products:
            if p.id == id:
                return p
        return None

    def list_products(self):
        if len(self.products) == 0:
            print("inventory is empty.")
        else:
            for p in self.products:
                print(p)


# ----------------------------
# TRANSACTION CLASS
# ----------------------------
class Transaction:
    def __init__(self, product_id, product_name, quantity, total_price):
        self.product_id = product_id
        self.product_name = product_name
        self.quantity = quantity
        self.total_price = total_price
        self.time = datetime.datetime.now()

    def __str__(self):
        return f"Bought {self.quantity} x {self.product_name} for ${self.total_price} on {self.time}"


# ----------------------------
# MAIN APP FUNCTIONS
# ----------------------------
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except:
            print(" enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except:
            print(" enter a valid number.")


# ----------------------------
# MAIN PROGRAM LOOP
# ----------------------------
def main():
    inventory = Inventory()
    transactions = []

    # Sample data
    inventory.add_product(Product(1, "shoes", 25.50, 50))
    inventory.add_product(Product(2, "shirt", 10.50, 25))
    inventory.add_product(Product(3, "pants", 10.00, 15))

    while True:
        print("\n=== Inventory ===")
        print("1. View inventory")
        print("2. Add product")
        print("3. Remove product")
        print("4. Buy product")
        print("5. View transactions")
        print("0. Exit")


        choice = read_int("Choose a option: ")

        if choice == 1:
            inventory.list_products()

        elif choice == 2:
            id = read_int("Enter product id: ")
            name = input("Enter  name: ")
            price = read_float("Enter price: ")
            quantity = read_int("Enter quantity: ")

            inventory.add_product(Product(id, name, price, quantity))

        elif choice == 3:
            id = read_int("Enter product id to remove: ")
            inventory.remove_product(id)

        elif choice == 4:
            id = read_int("Enter product id to buy: ")
            product = inventory.find_product(id)

            if product is None:
                print("Product not found.")
                continue

            qty = read_int("Enter quantity: ")

            if qty <= 0:
                print("Quantity must be positive.")
                continue

            if qty > product.quantity:
                print("Not enough stock.")
                continue

            total_price = product.price * qty
            product.update_quantity(product.quantity - qty)

            t = Transaction(product.id, product.name, qty, total_price)
            transactions.append(t)
            print("Purchase successful.")
            print(t)

        elif choice == 5:
            if len(transactions) == 0:
                print("No transactions yet.")
            else:
                for t in transactions:
                    print(t)

        elif choice == 0:
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


# Run the app
main()
