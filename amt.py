def main():
    try:
        # Prompt user for initial balance
        initial_balance = float(input("Enter your initial balance: ₹"))
        balance = initial_balance

        while True:
            print("\nChoose an option:")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Exit")

            choice = input("Enter your choice (1/2/3/4): ")

            if choice == '1':
                deposit_amount = float(input("Enter the amount to deposit: ₹"))
                balance += deposit_amount
                print(f"₹{deposit_amount:.2f} deposited successfully.")
                print(f"Updated balance: ₹{balance:.2f}")

            elif choice == '2':
                withdraw_amount = float(input("Enter the amount to withdraw: ₹"))
                if withdraw_amount > balance:
                    print("Insufficient funds. Withdrawal denied.")
                else:
                    balance -= withdraw_amount
                    print(f"₹{withdraw_amount:.2f} withdrawn successfully.")
                    print(f"Updated balance: ₹{balance:.2f}")

            elif choice == '3':
                print(f"Current balance: ₹{balance:.2f}")

            elif choice == '4':
                print("Thank you for using our service.")
                break

            else:
                print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

if __name__ == "__main__":
    main()


