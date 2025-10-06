def main():
    try:
        # Prompt user for initial balance and deposit amount
        initial_balance = float(input("Enter your initial balance: ₹"))
        deposit_amount = float(input("Enter the amount to deposit: ₹"))

        # Calculate updated balance
        updated_balance = initial_balance + deposit_amount

        # Display the updated balance
        print(f"Updated balance: ₹{updated_balance:.2f}")
    except ValueError:
        print("Please enter valid numeric values.")

if __name__ == "__main__":
    main()
