inventory = {
        101: {"name": "Laptop", "price": 50000, "stock": 5},
        102: {"name": "Mouse", "price": 800, "stock": 20},
        103: {"name": "Keyboard", "price": 1500, "stock": 10},
        104: {"name": "Monitor", "price": 12000, "stock": 4}
}

# 1: Display All Products

# Print the product ID, name, price, and stock of every product.

for id,details in inventory.items():
    print("Product Id:",id)
    print("Name:",details["name"])
    print("Price:",details["price"])
    print("Stock:",details["stock"])
    print("----------------")
# 2: Add a New Product

# Add the following product to the inventory.

# 105: {"name": "Printer", "price": 8500, "stock": 3}   

inventory[105]={
    "name": "Printer",
    "price": 8500,
    "stock": 3
}

# 3: Update Product Stock

# Update the stock of the Monitor from 4 to 8.
inventory[104].update({"stock":8})

# 4: Search for a Product

# Search for the product named "Mouse" and display all its details.
for id,details in inventory.items():
    if details["name"]=="Mouse":
        print("Product Id:",id)
        print("name:",details["name"])
        print("price:",details["price"])
        print("stock:",details["stock"])
# 5: Delete a Product

# Delete the product whose ID is 103.
inventory.pop(103)

# 6: Find Inventory Statistics

# Using a for loop:

# Find the most expensive product.
# Find the cheapest product.


expensive=0
cheap=list(inventory.values())[0]["price"]
for i in inventory.values():
    if i["price"] > expensive:
        expensive = i["price"]
        print("Expensive product:",i["name"],"&","Price",expensive)
    if i["price"] < cheap:
        cheap = i["price"]
        print("Cheapest product:",i["name"],"&","Price:",cheap)

print(inventory)