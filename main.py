# main.py - Main program file containing the entry point
from read import load_inventory
from operations import display_inventory, process_sale, process_restock

# Constants
PRODUCTS_FILE = "products.txt"

def display_menu():
    print("\n==== We Care Inventory ====")
    print("1. Sell product")
    print("2. Restock inventory")
    print("3. Display inventory")
    print("4. Exit")
    choice = input("Enter your choice: ")
    return choice

def main():
    items = load_inventory(PRODUCTS_FILE)
    
    while True:
        choice = display_menu()

        if choice == '1':
            process_sale(items, PRODUCTS_FILE)
        elif choice == '2':
            process_restock(items, PRODUCTS_FILE)
        elif choice == '3':
            display_inventory(items)
            input("Press Enter to continue...")
        elif choice == '4':
            print("Exiting system. Thank you!")
            break
        else:
            print("Invalid choice. Try again.")
    
if __name__ == '__main__':
    main()
