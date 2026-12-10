
balance = 0

while True:

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    match choice:

        case "1":
            if balance == 0:
                balance = 1000
                print("Account Created Successfully!")
            else:
                print("Account Already Exists!")

        case "2":
            amount = float(input("Enter Amount: "))

            if amount > 0:
                balance = balance + amount
                print("Money Deposited Successfully!")
            else:
                print("Invalid Amount!")

        case "3":
            amount = float(input("Enter Amount: "))

            if amount > 0 and balance - amount >= 1000:
                balance = balance - amount
                print("Money Withdrawn Successfully!")
            else:
                print("Insufficient Balance!")

        case "4":
            print("Your Balance is:", balance)

        case "5":
            print("Thank You!")
            break

        case 6:
            print("Invalid Choice!")
