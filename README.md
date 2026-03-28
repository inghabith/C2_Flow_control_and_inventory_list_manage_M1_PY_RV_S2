# 🛒 Automation of a Store's Daily Sales Records

## 📄 Description
This project is a command-line application that allows store owners to store the sales of the day and have a resume of them, showing names, amounts of products, amounts of sales, and the total of all daily sales. This project is a tool built for small store owners who need a fast and organized way to record their daily sales.
The objective of this project is to apply fundamental programming concepts such as modular programming, use of dictionaries, and lists.

## Process and Analysis
First, we analyzed the problem and the customer's needs. In this case, we took as a reference the owner of a typical store, who said that it was difficult to quickly capture and calculate sales information because he collected it by hand on paper.

Once the needs were identified, a flowchart was developed to organize and help understand the logic of what our system would be.

## Flowchart for the Sales Record Sistem.

<img width="560" height="1680" alt="Diagramas de flujo(1)" src="https://github.com/user-attachments/assets/e91d20fe-48a0-4bd0-b7da-a200884e76ec" />

Subsequently, we proceeded to create the code that would help us make the client's requests functional.

## How it works
The code is based on the use of dictionaries and lists that help us collect the information that the user enters as the program requests it.
The code is divided into three main functions:

1. Add Product - add_products()
The user is asked to enter the name, quantity, and unit price of the product. This information is stored in a dictionary and added to the products list. The user can keep adding products until they decide to stop.

2. Show Inventory - show_inventory()
This function displays all the products currently stored in the list in an organized way, showing the name, unit price, quantity, and subtotal for each one. If the inventory is empty, it shows a message indicating so.

3. Calculate Statistics - show_statistics()
This function calculates and displays the total revenue generated (sum of all subtotals) and the total number of products registered in the system.
