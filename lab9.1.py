transactions = []

for i in range(5):
    amount = float(input("Enter transaction value: "))
    transactions.append(amount)

largest = max(transactions)

average = sum(transactions) / len(transactions)

print("\nTransaction Values:", transactions)
print("Largest Transaction Amount:", largest)
print("Average Spend:", average)



