# operations.py - Core business logic functions
from write import save_inventory, create_sale_receipt, create_purchase_invoice, create_multi_purchase_invoice

def display_inventory(items):
    header = "ID | Product Name        | Brand           | Qty | Cost (Rs.) | Sell (Rs.) | Country"
    separator = "-" * len(header)
    
    print(separator)
    print(header)
    print(separator)
    
    for i, item in enumerate(items, 1):
        id_str = str(i)
        name = item['item_name'].ljust(20)
        brand = item['manufacturer'].ljust(15)
        stock = str(item['stock']).rjust(3)
        cost_price = str(int(item['base_price'])).rjust(10)
        selling_price = str(int(item['base_price'] * 2)).rjust(10)
        origin = item['origin']
        
        line = id_str.ljust(3) + "| " + name + "| " + brand + "| " + stock + " | " + cost_price + " | " + selling_price + " | " + origin
        print(line)
    
    print(separator)

def check_return_to_menu(input_value):
    if input_value == '0':
        print("Returning to main menu...")
        return True
    return False

def process_sale(items, products_file):
    display_inventory(items)
    basket = []
    purchase_tracker = {}

    while True:
        product_id = input("Enter the product ID (or 0 to return to main menu): ")
        
        # Check for return to menu command
        if check_return_to_menu(product_id):
            return
        
        if not product_id:
            break
            
        try:
            item_index = int(product_id) - 1
            if item_index < 0 or item_index >= len(items):
                print("Invalid product ID.")
                continue
                
            selected_item = items[item_index]
            quantity_input = input("Enter quantity to sell (or 0 to return to main menu): ")
            
            # Check for return to menu command
            if check_return_to_menu(quantity_input):
                return
            
            quantity = int(quantity_input)
            
            if quantity <= 0:
                print("Quantity must be positive.")
                continue

            previously_purchased = 0
            item_name = selected_item['item_name']
            if item_name in purchase_tracker:
                previously_purchased = purchase_tracker[item_name]
            total_quantity = previously_purchased + quantity
            
            bonus_items = (total_quantity // 3) - (previously_purchased // 3)
            total_needed = quantity + bonus_items

            if total_needed > selected_item['stock']:
                print("Only " + str(selected_item['stock']) + " units available (including free). try again with less number of quantity.")
                display_inventory(items)
                continue

            retail_price = int(selected_item['base_price'] * 2)
            selected_item['stock'] -= total_needed
            purchase_tracker[item_name] = total_quantity

            basket.append({
                "item_name": selected_item["item_name"],
                "manufacturer": selected_item["manufacturer"],
                "quantity": quantity,
                "bonus": bonus_items,
                "retail_price": retail_price
            })
            
            more_sale = input("Do you want to sell more? (y/n/0 to return to main menu): ").lower()
            
            # Check for return to menu command
            if check_return_to_menu(more_sale):
                # Save any changes before returning
                if basket:
                    save_inventory(items, products_file)
                return
            
            if more_sale != 'y':
                break
                
        except ValueError:
            print("Invalid input. Please enter a number.")

    if basket:
        customer_name_input = input("Enter your name (or 0 to return to main menu): ")
        
        # Check for return to menu command
        if check_return_to_menu(customer_name_input):
            # Save any changes before returning
            save_inventory(items, products_file)
            return
        
        create_sale_receipt(customer_name_input, basket)
        save_inventory(items, products_file)
    else:
        print("No items were purchased.")

def process_restock(items, products_file):
    display_inventory(items)
    purchase_list = []
    
    while True:
        product_id = input("Enter the product ID to buy (or 0 to return to main menu): ")
        
        # Check for return to menu command
        if check_return_to_menu(product_id):
            return
        
        if not product_id:
            break
            
        try:
            item_index = int(product_id) - 1
            if item_index < 0 or item_index >= len(items):
                print("Invalid product ID.")
                continue
                
            selected_item = items[item_index]
            quantity_input = input("Enter quantity to add (or 0 to return to main menu): ")
            
            # Check for return to menu command
            if check_return_to_menu(quantity_input):
                return
            
            quantity = int(quantity_input)
            
            if quantity <= 0:
                print("Quantity must be positive.")
                continue

            unit_cost = selected_item['base_price']
            selected_item['stock'] += quantity
            
            purchase_list.append({
                "item": selected_item,
                "quantity": quantity,
                "unit_cost": unit_cost
            })
            
            more_purchase = input("Do you want to purchase more? (y/n/0 to return to main menu): ").lower()
            
            # Check for return to menu command
            if check_return_to_menu(more_purchase):
                # Save any changes before returning
                if purchase_list:
                    save_inventory(items, products_file)
                return
            
            if more_purchase != 'y':
                break
                
        except ValueError:
            print("Invalid input. Please enter a number.")

    if purchase_list:
        if len(purchase_list) == 1:
            # Single product purchase
            purchase = purchase_list[0]
            create_purchase_invoice(purchase["item"], purchase["quantity"], purchase["unit_cost"])
        else:
            # Multiple product purchase
            create_multi_purchase_invoice(purchase_list)
        
        save_inventory(items, products_file)
    else:
        print("No items were purchased.")
