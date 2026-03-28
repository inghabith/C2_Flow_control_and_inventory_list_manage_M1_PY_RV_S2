from script import add_products, show_inventory, show_statistics

# Shared lists used across all functions
products = []
total = []

# Main menu loop - keeps running until the user chooses to exit
Menu = "yes"
while Menu == "yes":

    Option = input(f"""
{"-"*24} MAIN MENU {"-"*25}
1) Add product
2) Show inventory
3) Calculate statistics
4) Exit
{"="*60}
~ Please select an option:
➤  """)

    # Route to the correct function based on user input
    if Option == "1":
        add_products(products)

    elif Option == "2":
        show_inventory(products, total)

    elif Option == "3":
        show_statistics(total,products)

    elif Option == "4":
        print("Goodbye!")
        break
    else:
        # Handle invalid options without closing the program
        print("❌ Invalid option, please try again.")

"""This project is a command-line application that allows store owners to store the sales of the day and have
a resume of them, showing names, amounts of products, amounts of sales, and the total of all daily sales.
This project is a tool built for small store owners who need a fast and organized way to record their daily sales.
The objective of this project is to apply fundamental programming concepts such as modular programming, use of dictionaries, and lists."""