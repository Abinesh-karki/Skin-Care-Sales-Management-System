# write.py - Functions for writing data to files
import datetime

def save_inventory(items, filename):
    try:
        with open(filename, "w") as file:
            for item in items:
                line = item['item_name'] + "," + item['manufacturer'] + "," + str(item['stock']) + "," + str(item['base_price']) + "," + item['origin'] + "\n"
                file.write(line)
        print("Inventory saved successfully to", filename)
    except Exception as e:
        print("Error saving inventory:", e)

def create_sale_receipt(customer_name, basket):
    sale_datetime = datetime.datetime.now()
    formatted_datetime = sale_datetime.strftime("%Y-%m-%d %H:%M:%S")
    
    print("-" * 70)
    print(" " * 28 + "Bill details (WE CARE)")
    print("-" * 70)
    print("Customer name: " + customer_name + "\t\tDate & Time: " + formatted_datetime)
    print("-" * 70)
    print("Sold Products:")

    sales_total = 0
    bonus_items = 0
    for i, item in enumerate(basket, 1):
        name = item["item_name"]
        brand = item["manufacturer"]
        quantity = item["quantity"]
        bonus = item["bonus"]
        bonus_items += bonus
        item_price = item["retail_price"] * quantity
        sales_total += item_price

        print(str(i) + ". " + name + " (" + brand + ") - Quantity: " + str(quantity + bonus))

    print("-" * 70)
    print("Total: Rs " + str(sales_total))
    if bonus_items > 0:
        print("**** You have got " + str(bonus_items) + " free products ****")
    print("-" * 70)
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = "Sale_" + customer_name + "_" + timestamp + ".txt"
    
    with open(filename, "w") as receipt_file:
        receipt_file.write("-" * 70 + "\n")
        receipt_file.write(" " * 28 + "Bill details (WE CARE)\n")
        receipt_file.write("-" * 70 + "\n")
        receipt_file.write("Customer name: " + customer_name + "\t\tDate & Time: " + formatted_datetime + "\n")
        receipt_file.write("-" * 70 + "\n")
        receipt_file.write("Sold Products:\n")
        
        for i, item in enumerate(basket, 1):
            name = item["item_name"]
            brand = item["manufacturer"]
            quantity = item["quantity"]
            bonus = item["bonus"]
            receipt_file.write(str(i) + ". " + name + " (" + brand + ") - Quantity: " + str(quantity + bonus) + "\n")
            
        receipt_file.write("-" * 70 + "\n")
        receipt_file.write("Total: Rs " + str(sales_total) + "\n")
        if bonus_items > 0:
            receipt_file.write("**** You have got " + str(bonus_items) + " free products ****\n")
        receipt_file.write("-" * 70 + "\n")

def create_purchase_invoice(product, quantity, unit_cost):
    purchase_datetime = datetime.datetime.now()
    formatted_datetime = purchase_datetime.strftime("%Y-%m-%d %H:%M:%S")
    
    subtotal = unit_cost * quantity
    tax = subtotal * 0.13
    grand_total = subtotal + tax
    
    print("-" * 70)
    print(" " * 28 + "Purchase Invoice (WE CARE)")
    print("-" * 70)
    print("Date & Time: " + formatted_datetime)
    print("Product: " + product['item_name'] + " (" + product['manufacturer'] + ")")
    print("Purchased Quantity: " + str(quantity))
    print("Unit Price: Rs " + str(unit_cost))
    print("Subtotal: Rs " + str(subtotal))
    print("VAT (13%): Rs " + str(tax))
    print("Total Payable: Rs " + str(grand_total))
    print("-" * 70)
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = "Purchase_" + product['item_name'] + "_" + timestamp + ".txt"
    
    with open(filename, "w") as invoice_file:
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write(" " * 28 + "Purchase Invoice (WE CARE)\n")
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write("Date & Time: " + formatted_datetime + "\n")
        invoice_file.write("Product: " + product['item_name'] + " (" + product['manufacturer'] + ")\n")
        invoice_file.write("Purchased Quantity: " + str(quantity) + "\n")
        invoice_file.write("Unit Price: Rs " + str(unit_cost) + "\n")
        invoice_file.write("Subtotal: Rs " + str(subtotal) + "\n")
        invoice_file.write("VAT (13%): Rs " + str(tax) + "\n")
        invoice_file.write("Total Payable: Rs " + str(grand_total) + "\n")
        invoice_file.write("-" * 70 + "\n")

def create_multi_purchase_invoice(purchase_list):
    purchase_datetime = datetime.datetime.now()
    formatted_datetime = purchase_datetime.strftime("%Y-%m-%d %H:%M:%S")
    
    print("-" * 70)
    print(" " * 28 + "Multi-Purchase Invoice (WE CARE)")
    print("-" * 70)
    print("Date & Time: " + formatted_datetime)
    print("-" * 70)
    print("Purchased Products:")

    total_subtotal = 0
    for i, purchase in enumerate(purchase_list, 1):
        product = purchase["item"]
        quantity = purchase["quantity"]
        unit_cost = purchase["unit_cost"]
        subtotal = unit_cost * quantity
        total_subtotal += subtotal

        print(str(i) + ". " + product['item_name'] + " (" + product['manufacturer'] + ") - Quantity: " + str(quantity) + " - Subtotal: Rs " + str(subtotal))

    total_tax = total_subtotal * 0.13
    grand_total = total_subtotal + total_tax
    
    print("-" * 70)
    print("Subtotal: Rs " + str(total_subtotal))
    print("VAT (13%): Rs " + str(total_tax))
    print("Total Payable: Rs " + str(grand_total))
    print("-" * 70)
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = "Multi_Purchase_" + timestamp + ".txt"
    
    with open(filename, "w") as invoice_file:
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write(" " * 28 + "Multi-Purchase Invoice (WE CARE)\n")
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write("Date & Time: " + formatted_datetime + "\n")
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write("Purchased Products:\n")
        
        for i, purchase in enumerate(purchase_list, 1):
            product = purchase["item"]
            quantity = purchase["quantity"]
            unit_cost = purchase["unit_cost"]
            subtotal = unit_cost * quantity
            invoice_file.write(str(i) + ". " + product['item_name'] + " (" + product['manufacturer'] + ") - Quantity: " + str(quantity) + " - Subtotal: Rs " + str(subtotal) + "\n")
            
        invoice_file.write("-" * 70 + "\n")
        invoice_file.write("Subtotal: Rs " + str(total_subtotal) + "\n")
        invoice_file.write("VAT (13%): Rs " + str(total_tax) + "\n")
        invoice_file.write("Total Payable: Rs " + str(grand_total) + "\n")
        invoice_file.write("-" * 70 + "\n")
