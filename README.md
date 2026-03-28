# 🛒 Automation of a Store's Daily Sales Records

## 📄 Description
This project is a command-line application that allows store owners to record and summarize their daily sales. It shows product names, quantities, subtotals, and the total revenue of the day — all from the terminal, without external dependencies.

The objective is to apply fundamental programming concepts such as modular programming, dictionaries, lists, loops, and conditionals.

## Process and Analysis
First, we analyzed the problem and the customer's needs. In this case, we took as a reference the owner of a typical store, who said that it was difficult to quickly capture and calculate sales information because he collected it by hand on paper.

Once the needs were identified, a flowchart was developed to organize and help understand the logic of what our system would be.

## Flowchart
<img width="3594" height="1056" alt="semana 2 review" src="https://github.com/user-attachments/assets/2684a342-08f9-4589-ab25-773c1b1c14ad" />

## How it works
The code is based on dictionaries and lists that store the information the user enters as the program requests it. It is divided into three main functions:

1. Add product — add_products()
The user enters the name, quantity, and unit price of the product. The subtotal is calculated automatically and everything is stored as a dictionary inside a list. The user can keep adding products until they decide to stop.

2. Show inventory — show_inventory()
Displays all registered products with their name, unit price, quantity, and subtotal. If the inventory is empty, it shows a message indicating so.

3. Calculate statistics — show_statistics()
Calculates and displays the total revenue for the day (sum of all subtotals) and the total number of products registered.

## Status
> This project is currently running and working as a fully functional solution for small business owners.
