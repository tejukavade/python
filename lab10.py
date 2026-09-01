product_names = []
product_prices = []
product_qty = []

while True:
    print("=" * 45)
    print("1. Add product")
    print("2. Delete product")
    print("3. Update product price")
    print("4. Display all products (traverse)")
    print("5. Search product (by name)")
    print("6. Sort products by price (ascending)")
    print("7. Sort products by price (descending)")
    print("8. Sort products by name (alphabetical)")
    print("9. Show costliest / cheapest product")
    print("10. Exit")
    print("=" * 45)

    choice = input("Enter your choice (1-10): ").strip()

    # 1. ===========Add product============
    if choice == "1":
        name = input("Enter product name: ").strip()

        try:
            price = float(input("Enter product price: "))
            qty = int(input("Enter product quantity: "))

            if price < 0 or qty < 0:
                print("Price and quantity cannot be negative.")
                continue

            product_names.append(name)
            product_prices.append(price)
            product_qty.append(qty)

            print("Product added successfully!")

        except ValueError:
            print("Invalid price or quantity.")

    # 2. ============Delete product=========
    elif choice == "2":
        name = input("Enter product name to delete: ").strip()

        if name in product_names:
            index = product_names.index(name)

            product_names.pop(index)
            product_prices.pop(index)
            product_qty.pop(index)

            print("Product deleted successfully!")
        else:
            print("Product not found.")

    # 3. =========Update product price===========
    elif choice == "3":
        name = input("Enter product name: ").strip()

        if name in product_names:
            index = product_names.index(name)

            try:
                new_price = float(input("Enter new price: "))

                if new_price < 0:
                    print("Price cannot be negative.")
                else:
                    product_prices[index] = new_price
                    print("Product price updated successfully!")

            except ValueError:
                print("Invalid price.")
        else:
            print("Product not found.")

    # 4. ===========Display all products===============
    elif choice == "4":
        if len(product_names) == 0:
            print("No products available.")
        else:
            print("\n--- Product Inventory ---")

            for i in range(len(product_names)):
                print(
                    f"Index: {i} | "
                    f"Name: {product_names[i]} | "
                    f"Price: ₹{product_prices[i]:.2f} | "
                    f"Quantity: {product_qty[i]}"
                )

    # 5. =========Search product by name==============
    elif choice == "5":
        name = input("Enter product name to search: ").strip()

        if name in product_names:
            index = product_names.index(name)

            print("Product found!")
            print(f"Index: {index}")
            print(f"Name: {product_names[index]}")
            print(f"Price: ₹{product_prices[index]:.2f}")
            print(f"Quantity: {product_qty[index]}")
        else:
            print("Product not found.")

    # 6. ============Sort by price ascending==================
    elif choice == "6":
        if len(product_names) == 0:
            print("No products available.")
        else:
            products = list(zip(product_names, product_prices, product_qty))
            products.sort(key=lambda x: x[1])

            product_names = [p[0] for p in products]
            product_prices = [p[1] for p in products]
            product_qty = [p[2] for p in products]

            print("Products sorted by price (ascending).")

            for i in range(len(product_names)):
                print(
                    f"{i}. {product_names[i]} - "
                    f"₹{product_prices[i]:.2f} - "
                    f"Qty: {product_qty[i]}"
                )

    # 7. ================Sort by price descending===========
    elif choice == "7":
        if len(product_names) == 0:
            print("No products available.")
        else:
            products = list(zip(product_names, product_prices, product_qty))
            products.sort(key=lambda x: x[1], reverse=True)

            product_names = [p[0] for p in products]
            product_prices = [p[1] for p in products]
            product_qty = [p[2] for p in products]

            print("Products sorted by price (descending).")

            for i in range(len(product_names)):
                print(
                    f"{i}. {product_names[i]} - "
                    f"₹{product_prices[i]:.2f} - "
                    f"Qty: {product_qty[i]}"
                )

    # 8.============= Sort by name alphabetically==========
    elif choice == "8":
        if len(product_names) == 0:
            print("No products available.")
        else:
            products = list(zip(product_names, product_prices, product_qty))
            products.sort(key=lambda x: x[0].lower())

            product_names = [p[0] for p in products]
            product_prices = [p[1] for p in products]
            product_qty = [p[2] for p in products]

            print("Products sorted by name (alphabetically).")

            for i in range(len(product_names)):
                print(
                    f"{i}. {product_names[i]} - "
                    f"₹{product_prices[i]:.2f} - "
                    f"Qty: {product_qty[i]}"
                )

    # 9============== Costliest===================
    elif choice == "9":
        if len(product_names) == 0:
            print("No products available.")
        else:
            expensive_index = product_prices.index(max(product_prices))
            cheap_index = product_prices.index(min(product_prices))

            print("\n--- Costliest Product ---")
            print(f"Name: {product_names[expensive_index]}")
            print(f"Price: ₹{product_prices[expensive_index]:.2f}")
            print(f"Quantity: {product_qty[expensive_index]}")

            print("\n--- Cheapest Product ---")
            print(f"Name: {product_names[cheap_index]}")
            print(f"Price: ₹{product_prices[cheap_index]:.2f}")
            print(f"Quantity: {product_qty[cheap_index]}")

    # 10. ==============Exit===================
    elif choice == "10":
        print("Thank you! Exiting inventory system.")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 10.")




