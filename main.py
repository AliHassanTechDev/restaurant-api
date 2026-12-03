expenses = []

def add_expense(name, amount):
    expenses.append({"name": name, "amount": amount})
    print(f"Added: {name} - Rs {amount}")

def show_expenses():
    if not expenses:
        print("Koi kharch nahi hai.")
        return
    for e in expenses:
        print(f"{e['name']}: Rs {e['amount']}")

def total_expense():
    return sum(e["amount"] for e in expenses)

while True:
    print("\n1. Kharch add karein")
    print("2. Sab kharch dekhein")
    print("3. Total dekhein")
    print("4. Band karein")
    choice = input("Option chunein: ")

    if choice == "1":
        name = input("Kharch ka naam: ")
        amount = float(input("Rupay: "))
        add_expense(name, amount)
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        print("Total: Rs", total_expense())
    elif choice == "4":
        print("Khuda hafiz!")
        break
    else:
        print("Ghalat option. 1 se 4 tak chunein.")