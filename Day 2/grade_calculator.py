def main():
    print("=" * 50)
    print(f"{'STUDENT GRADING SYSTEM':^50}")
    print("=" * 50)

    while True:
        # Ask for the student's name
        name = input("\nEnter student's name: ")

        # Ask for marks in 3 subjects
        try:
            mark1 = float(input("Enter marks for Subject 1: "))
            mark2 = float(input("Enter marks for Subject 2: "))
            mark3 = float(input("Enter marks for Subject 3: "))
        except ValueError:
            print("\n[!] Invalid input. Please enter numbers only. Let's try again.")
            continue 

        # Calculate the average
        average = (mark1 + mark2 + mark3) / 3

        # Determine the grade based on the average
        if average >= 75:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 40:
            grade = "C"
        else:
            grade = "Fail"

        # --- CLEAN FORMATTED OUTPUT ---
        print("\n" + "-" * 35)
        print(f"{'REPORT CARD':^35}")
        print("-" * 35)
        
        # {text:<15} aligns the text to the left with 15 spaces
        # {value:>10.2f} aligns the number to the right with 10 spaces and 2 decimals
        print(f"{'Student Name:':<15} {name:>18}")
        print("-" * 35)
        print(f"{'Subject 1:':<15} {mark1:>18.2f}")
        print(f"{'Subject 2:':<15} {mark2:>18.2f}")
        print(f"{'Subject 3:':<15} {mark3:>18.2f}")
        print("-" * 35)
        print(f"{'Average:':<15} {average:>18.2f}")
        print(f"{'Final Grade:':<15} {grade:>18}")
        print("-" * 35)

        # Ask to exit AFTER calculating and showing the grade
        choice = input("\nType 'exit' to quit, or press Enter for the next student: ")
        if choice.strip().lower() == 'exit':
            print("\nExiting the grading system. Goodbye!")
            break

# Run the program with a safety net for sudden stops (like Ctrl+C)
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram forced to stop. Goodbye!")