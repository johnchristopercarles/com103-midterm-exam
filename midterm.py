categories = ["Food & Drinks", "Transportation", "Mobile/Internet", "School Supplies", "Entertainment"]

name = input("Name: ")
budget = float(input("Budget: "))

print("\nCategories:")
for i in range(5):
    print(i+1, categories[i])

total = 0
expenses = []

for i in range(4):
    c = int(input("Category (1-5 or 0 skip): "))
    if c != 0:
        amount = float(input("Amount: "))
        total += amount
        expenses.append((categories[c-1], amount))


print("\n----- RECEIPT -----")
print("Name:", name)
print("-------------------")

for item, price in expenses:
    print(item, " - ", price)

print("-------------------")
print("Total: ", total)
print("Budget:", budget)
print("Left:  ", budget - total)
print("-------------------")
