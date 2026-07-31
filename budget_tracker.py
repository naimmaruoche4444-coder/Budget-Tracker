# Budget Tracker CLI
# Author: naimmaruoche4444-coder
# Version: 1.0
print("=== Budget Tracker ===")
file = open("expenses.csv", "a")
liste_1 = []
liste_2 = []
s = int(input("Set budget limit: "))

while True:
    c = input("1_Add expense\n2_View all\n3_View by category\n4_Exit\nChoose: ")
    
    if c == "1":
        a = input("Name of the expense: ")
        liste_1.append(a)
        b = int(input("Expense size: "))
        liste_2.append(b)
        total = sum(liste_2)
        if total <= s:
            file.write(f"{a},{b}\n")
            print("Expense added ✅")
            print(f"Total spent: {total}")
        else:
            liste_1.pop()
            liste_2.pop()
            print("Budget exceeded ⚠️")
    
    elif c == "2":
        for u, x in zip(liste_1, liste_2):
            print(f"{u} _ {x}")
    
    elif c == "3":
        o = input("Category name: ")
        for u, x in zip(liste_1, liste_2):
            if u == o:
                print(f"{u} _ {x}")
    
    elif c == "4":
        file.close()
        break