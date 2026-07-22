# Function to read product data from a file and return it as a dictionary
def read_products(filename="products.txt"):
    products = {}  # Initialize an empty dictionary to store product details

    try:
        with open(filename, 'r') as file:  # Open the file in read mode
            lines = file.readlines()  # Read all lines from the file

        item_id = 1  # Initialize product ID starting from 1
        for line in lines:  # Loop through each line in the file
            parts = line.split(",")  # Split the line into parts by comma (CSV format)
            if len(parts) == 5:  # Ensure that exactly 5 fields exist (name, brand, quantity, price, country)
                products[item_id] = [part.replace("\n", "") for part in parts]
                item_id = item_id + 1  # Increment product ID for next entry

    except FileNotFoundError:  # Handle case if the file does not exist
        print("File not found: " + filename)

    except Exception as e:  # Handle any other exception that may occur
        print("Error reading the file " + filename + ": " + str(e))

    return products  # Return the dictionary containing all product data
