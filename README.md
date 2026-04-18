categories = ["Food & Drinks", "Transportation", "Mobile/Internet", "School Supplies", "Entertainment"]   Run the program to start.

name = input("Name: ") Enter your name when asked, then press Enter.

budget = float(input("Budget: ")) Enter your budget (the total money you have), then press Enter.


print("\nCategories:")                 The program will display a list of 5 categories:
Food & Drinks
Transportation
Mobile/Internet
School Supplies

for i in range(5):
    print(i+1, categories[i])

total = 0
expenses = []

for i in range(4):
    c = int(input("Category (1-5 or 0 skip): "))   You will be asked to enter expenses 4 times:
Type a number from 1 to 5 to choose a category.
If you do not want to add an expense, type 0 to skip.
After choosing a category, enter the amount of money spent.
The program will record each expense and add it to the total.
After all entries are done, a receipt will be displayed showing:
Your name

    if c != 0:
        amount = float(input("Amount: "))
        total += amount
        expenses.append((categories[c-1], amount)) 




        
 The list of categories and amounts you entered
The total amount spent
Your budget
The remaining balance (budget minus total expenses)
Review your receipt to see how much you spent and how much money you have left.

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
