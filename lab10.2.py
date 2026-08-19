inventory = {
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Printer",
    "Headphones",
    "Webcam"
}

item = input("Enter the product name to search: ").strip()

if item in inventory:
    index = inventory.index(item)
    print(f"Item found: {item}")
    print(f"Index location: {index}")
else:
    print(f"Item '{item}' was not found in the inventory.")