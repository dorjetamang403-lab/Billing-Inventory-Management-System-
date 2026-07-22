from datetime import datetime  # Import datetime module to handle timestamps

# Function to save product data to a file
def save_products(filename, products):
    try:
        with open(filename, 'w') as file:  # Open the specified file in write mode
            for details in products.values():  # Iterate through all product details
                file.write(",".join(details) + "\n")  # Join product fields with commas and add newline
    except Exception as e:  # Catch and report any exception during the file write
        print("Error saving products to " + filename + ": " + str(e))

# Function to save a single invoice to a uniquely named file
def save_invoice(invoice_lines, buyer_name):
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # Generate current timestamp in custom format
        filename = "Invoice_" + buyer_name + "_" + timestamp + ".txt"  # Build filename from buyer name and timestamp

        with open(filename, 'w') as file:  # Open the invoice file in write mode
            file.write("\n".join(invoice_lines))  # Write all invoice lines joined by newlines

        print("Invoice saved to: " + filename)
    except Exception as e:  # Handle and report any error during invoice saving
        print("Error saving invoice for " + buyer_name + ": " + str(e))

# Function to append a copy of invoice to a master invoice record file
def append_invoice_copy(invoice_lines):
    try:
        with open("invoice_copy.txt", 'a') as file:  # Open master invoice copy file in append mode
            file.write("\n".join(invoice_lines) + "\n" + "-" * 50 + "\n")  # Append invoice and a separator line
    except Exception as e:  # Handle and report any file error
        print("Error appending invoice copy: " + str(e))
