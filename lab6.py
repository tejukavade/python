print("\n ----EXERCISE 1: RECEIPT NUMBER PATTERN ----")
rows = int(input("enter number of rows for receipt pattern:"))

print("\n Generated pattern :")
for i in  range (1, rows +1):
    for j in range(1, i+ 1):
        print(i, end=" ")
print()