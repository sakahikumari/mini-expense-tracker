while True:
    print("\n  💸  Menu Of Expense Tracker")
    print("1. Add Expense(Amount + Category)")
    print("2. View All Expenses")
    print("3. Show Total Expenses")
    print("4. Exist")

    choice=input("Entre your choice:")

    if choice=="1":
        amount=int(input("Entre Amount:"))
        category=input("Entre Category:")
        with open("exp.txt","a") as f:
            f.write(f"{amount},{category}\n")
            print("Add Expenses succesfull")
    elif choice=="2":
        try:
            with open("exp.txt","r") as f:
                empty=True
                for line in f:
                    empty=False
                    amount,category=line.strip().split(",")
                    print(f"Amount:{amount}|Category:{category}")
                if empty:
                    print("no record found")
        except FileNotFoundError:
            print("file doesn't exist")

    elif choice=="3":
        try:
          total=0
          with open("exp.txt","r") as f:
              for line in f:
                  amount,category=line.strip().split(",")
                  total+=int(amount)
              print("Total Expenses:",total)
                  
        except FileNotFoundError:
            print("file doesn't exist")

    elif choice=="4":
        print("now you exist ----")
        print("thanks you for using Expense Tracker")
        break

    else:
        print("invalid number please number choose according to menu")
 