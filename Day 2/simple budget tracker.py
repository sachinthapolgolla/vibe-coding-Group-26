def get_clean_number(prompt, allow_exit=False):
    # This helper function safely cleans up user input
    while True:
        user_input = input(prompt)
        
        # Check if the user wants to exit
        if allow_exit and user_input.strip().lower() == 'done':
            return "done"
            
        # Remove commas, spaces, and the letters 'LKR' or 'lkr' just in case
        clean_input = user_input.replace(',', '').replace('LKR', '').replace('lkr', '').strip()
        try:
            return float(clean_input)
        except ValueError:
            print("[!] Invalid input. Please enter numbers only (e.g., 5000).")

def calculate_budget():
    print("=" * 45)
    print("{:^45}".format("MONTHLY BUDGET CALCULATOR"))
    print("=" * 45)

    # The while loop keeps the calculator running until "done" is typed
    while True:
        print("\n" + "*" * 45)
        
        # Ask for the total monthly budget in LKR, allowing 'done' to exit
        total_budget = get_clean_number("Enter total monthly budget (or type 'done'): LKR ", allow_exit=True)
        
        # If the user typed "done", break the loop and end the program
        if total_budget == "done":
            print("\nExiting the budget calculator. Goodbye!")
            break
        
        # Ask for 3 separate expenses in LKR
        print("\nPlease enter your 3 main expenses for the month:")
        expense1 = get_clean_number("Expense 1: LKR ")
        expense2 = get_clean_number("Expense 2: LKR ")
        expense3 = get_clean_number("Expense 3: LKR ")

        # Calculate total expenses and the remaining balance
        total_expenses = expense1 + expense2 + expense3
        remaining_balance = total_budget - total_expenses

        # --- CLEAN FORMATTED OUTPUT ---
        print("\n" + "-" * 45)
        print("{:^45}".format("BUDGET SUMMARY"))
        print("-" * 45)
        
        # {:<20} aligns text left, {:>15,.2f} aligns numbers right with commas and 2 decimals
        print("{:<20} LKR {:>15,.2f}".format("Total Budget:", total_budget))
        print("{:<20} LKR {:>15,.2f}".format("Total Expenses:", total_expenses))
        print("-" * 45)
        print("{:<20} LKR {:>15,.2f}".format("Remaining Balance:", remaining_balance))
        print("-" * 45)

        # Provide a quick status message based on the remaining balance
        if remaining_balance < 0:
            print("\nWarning: You are over budget this month!")
        elif remaining_balance == 0:
            print("\nYou have exactly hit your budget limit.")
        elif remaining_balance < 500:
            print("\nWarning :Low Funds")
        else:
            print("\nGreat job! You stayed safely under budget.")

# Run the program safely
if __name__ == "__main__":
    try:
        calculate_budget()
    except KeyboardInterrupt:
        print("\n\nProgram forced to stop. Goodbye!")
    except Exception as e:
        print("\nAn unexpected error occurred:", e)