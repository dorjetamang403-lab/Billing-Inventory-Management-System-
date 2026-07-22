from datetime import datetime  # Import datetime module for potential date use although it is not used directly
from read import read_products  # Import function to read products from file
from write import save_products  # Import function to save products to file
from operation import display_products, sell_products, restock_product, add_new_product  # Import operations

# Defines the main function that controls the program
def main():
    print("\n==== WeCare Skincare Product System ====")
    print("1. Sell Product")
    print("2. Purchase Product")
    print("3. Exit")
    print("----------------------------------------")

    file_name = "products.txt"  # Name of the file where products are stored
    products = read_products(file_name)  # Load product data from file

    while True:  # Infinite loop for menu until exit
        choice = input("Enter your choice (1-3): ")  

        if choice == "1":  # If user chooses to sell product
            display_products(products)  # Show available products
            sell_products(products)  # Call function to sell products

        elif choice == "2":  # If user chooses purchase/restock option
            while True:  # Submenu loop
                display_products(products)  # Show current products
                print("\n---- Purchase Product ----")
                print("a. Restock Product")
                print("b. Add New Product")
                print("c. Exit to Main Menu")
                print("--------------------------")
                sub_choice = input("Enter your option (a/b/c): ") 

                if sub_choice == "a":  # Restock product option
                    display_products(products)  # Show products
                    restock_product(products)  # Call restocking function

                elif sub_choice == "b":  # Add new product option
                    add_new_product(products)  # Call function to add product

                elif sub_choice == "c":  # Exit to main menu
                    break  # Break out of submenu loop

                else:  # Handle invalid submenu input
                    print("Invalid input. Try again.")

        elif choice == "3":  # Exit the program
            save_products(file_name, products)  # Save product data to file
            print("Exiting program.")  
            break  # Exit main loop

        else:  # Handle invalid main menu input
            print("Invalid input. Please select from 1 to 3.")

# Entry point of the program
if __name__ == "__main__":  # Check if the script is run directly
    main()  # Call the main function
