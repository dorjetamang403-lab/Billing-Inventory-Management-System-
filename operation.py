from datetime import datetime  # Importing datetime module to get current date
from write import save_invoice, append_invoice_copy  # Import functions to save invoices

# Function to display all products in a formatted table
def display_products(products):
    print("")  # Print a blank line
    print("ID\tProduct Name\t\tBrand\t\tQty\tPrice\tCountry") 
    print("----------------------------------------------------------------------")  
    for pid in products:  # Loop through all product IDs
        p = products[pid]  # Get product details
        price = int(float(p[3])) * 2  # Selling price is 200% of original price

        # Print product details using tabs
        print(str(pid) + "\t" + p[0] + "\t" * (2 if len(p[0]) < 16 else 1) + p[1] + "\t" * (2 if len(p[1]) < 8 else 1) + p[2] + "\t" + str(price) + "\t" + p[4])

# Function to generate an invoice (returns list of strings)
def generate_bill(customer_name, product, brand, quantity, free_items, unit_price, subtotal, vat, total):
    lines = []  # List to store invoice lines
    lines.append("============== INVOICE ==============")
    lines.append("Customer Name: " + customer_name)  
    lines.append("Date: " + str(datetime.now().date())) 
    lines.append("-------------------------------------")  
    lines.append("Product     : " + product) 
    lines.append("Brand       : " + brand)  
    lines.append("Quantity    : " + str(quantity)) 
    lines.append("Free Items  : " + str(free_items))  
    lines.append("Unit Price  : " + str(unit_price)) 
    lines.append("Subtotal    : " + str(subtotal)) 
    lines.append("VAT(13%)    : " + str(round(vat, 2)))  
    lines.append("Total Price : " + str(round(total, 2)))  # Total price after VAT
    lines.append("-------------------------------------")  
    lines.append("Thank you for your purchasing!")  
    lines.append("=====================================")  
    return lines  # Return the invoice list

# Function to sell products
def sell_products(products):
    while True:  # Loop until valid customer name is entered
        buyer_name = input("Enter customer name: ") 
        if buyer_name.isalpha():  # Check if name contains only letters
            break  # Valid name, exit loop
        else:
            print("Customer name must contain only letters. Please try again.")  

    invoice_entries = []  # List to keep track of sold items for invoice
    last_pid = None  # Track last product ID sold (used for invoice)

    while True:  # Loop for selling multiple items
        try:
            pid_input = input("Enter product ID to sell (0 to stop): ") 
            if not pid_input.isdigit():  # Validate numeric input
                print("Enter a valid numeric product ID.")  
                continue  # Repeat loop
            pid = int(pid_input)  # Convert to integer
            if pid == 0:  # Stop condition
                break
            if pid not in products:  # Check if product exists
                print("Invalid product ID.")  
                continue  # Repeat loop

            qty_input = input("Enter quantity to sell: ") 
            if not qty_input.isdigit():  # Validate numeric input
                print("Enter a valid numeric quantity.")  
                continue
            qty = int(qty_input)  # Convert to integer

            stock_qty = int(products[pid][2])  # Current stock quantity
            unit_price = int(float(products[pid][3])) * 2  # Selling price

            if qty > stock_qty:  # Check stock availability
                print("Not enough stock.")  
                continue

            free_items = qty // 3  # Calculate free items (Buy 3 Get 1)
            total_deduct = qty + free_items  # Total quantity to deduct
            products[pid][2] = str(stock_qty - total_deduct)  # Update stock
            subtotal = qty * unit_price  # Subtotal before VAT
            vat = subtotal * 0.13  # VAT at 13%
            total_price = subtotal + vat  # Final total price

            # Store sale info in invoice list
            line = products[pid][0] + "\t" + str(qty) + "\t" + str(unit_price) + "\t" + str(total_price)
            invoice_entries.append(line)

            print("Product sold successfully!") 

            # Display the invoice on console
            print("")
            print("============== INVOICE ==============")
            print("Customer Name: " + buyer_name)
            print("Date: " + str(datetime.now().date()))
            print("-------------------------------------")
            print("Product     : " + products[pid][0])
            print("Brand       : " + products[pid][1])
            print("Quantity    : " + str(qty))
            print("Free Items  : " + str(free_items))
            print("Unit Price  : " + str(unit_price))
            print("Subtotal    : " + str(subtotal))
            print("VAT(13%)    : " + str(round(vat, 2)))
            print("Total Price : " + str(round(total_price, 2)))
            print("-------------------------------------")
            print("Thank you for your purchase!")
            print("=====================================")

            last_pid = pid  # Save last product sold

        except Exception as e:  # Catch any errors
            print("An error occurred: " + str(e))  

    if invoice_entries and last_pid is not None:  # If any product was sold
        # Generate final invoice
        bill = generate_bill(
            buyer_name,
            products[last_pid][0],
            products[last_pid][1],
            qty,
            free_items,
            unit_price,
            subtotal,
            vat,
            total_price
        )
        save_invoice(bill, buyer_name)  # Save invoice to file
        append_invoice_copy(bill)  # Append to master invoice file
        print("Invoice generated and saved.")

# Function to restock existing product
def restock_product(products):
    try:
        pid_input = input("Enter product ID to restock: ")
        if not pid_input.isdigit():
            print("Invalid input. Please enter a numeric ID.")
            return
        pid = int(pid_input)

        if pid not in products:
            print("Product ID does not exist.")
            return

        qty_input = input("Enter quantity to add: ")
        if not qty_input.isdigit():
            print("Invalid input. Please enter a numeric quantity.")
            return
        qty = int(qty_input)

        current_stock = int(products[pid][2])
        new_stock = current_stock + qty
        products[pid][2] = str(new_stock)
        print("Stock updated successfully.")

        # Invoice details
        customer_name = "Restock Entry"
        product = products[pid][0]
        brand = products[pid][1]
        unit_price = int(float(products[pid][3])) * 2
        total_price = qty * unit_price

        # Print invoice
        print("")
        print("============== INVOICE ==============")
        print("Customer Name: " + customer_name)
        print("Date: " + str(datetime.now().date()))
        print("-------------------------------------")
        print("Product     : " + product)
        print("Brand       : " + brand)
        print("Quantity    : " + str(qty))
        print("Unit Price  : " + str(unit_price))
        print("Total Price : " + str(total_price))
        print("-------------------------------------")
        print("Thank you for your purchase!")
        print("=====================================")

        # Save invoice to file
        bill = [
            "============== INVOICE ==============",
            "Customer Name: " + customer_name,
            "Date: " + str(datetime.now().date()),
            "-------------------------------------",
            "Product     : " + product,
            "Brand       : " + brand,
            "Quantity    : " + str(qty),
            "Unit Price  : " + str(unit_price),
            "Total Price : " + str(total_price),
            "-------------------------------------",
            "Thank you for your purchase!",
            "====================================="
        ]
        save_invoice(bill, "restock_" + str(pid))
        append_invoice_copy(bill)
        print("Restock invoice generated and saved.")

    except Exception as e:
        print("An error occurred while restocking: " + str(e))

# Function to add a new product to the inventory
def add_new_product(products):
    try:
        pid_input = input("Enter new product ID: ")  # Input new product ID
        if not pid_input.isdigit():  # Validate input
            print("Invalid Product ID. Must be a number.")  
            return
        pid = int(pid_input)  # Convert to integer

        if pid in products:  # Check for duplicates
            print("Product ID already exists.")  
            return

        # Input product details
        name = input("Enter product name: ")
        brand = input("Enter brand name: ")
        qty = input("Enter quantity: ")
        price = input("Enter unit price: ")
        country = input("Enter country of origin: ")

        # Validate inputs
        if name == "" or brand == "" or country == "":
            print("Fields cannot be empty.")  
            return
        if not qty.isdigit():
            print("Quantity must be a number.") 
            return
        if not price.replace(".", "", 1).isdigit():
            print("Price must be a valid number.")  
            return

        # Add product to dictionary
        products[pid] = [name, brand, qty, price, country]
        print("New product added successfully.")  

    except Exception as e:  # Catch errors
        print("An error occurred: " + str(e))  # Display error
