print("Welcome to the Pattern Generator and Number Analyzer!")

while True:
    print("\nSelect an option:")
    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a Range of Numbers")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '5':
        print("Exiting the program. Goodbye!")
        break

    elif choice in ['1', '2', '3']:
        rows = int(input("Enter the number of rows for the pattern: "))

        if rows <= 0:
            print("Invalid input! Please enter a positive number of rows.")
            continue

        print("\nPattern:")
        
        if choice == '1':
            for i in range(1, rows + 1):
                for j in range(i):
                    print("*", end="")
                print()

        elif choice == '2':
            for i in range(1, rows + 1):
                for s in range(rows - i):
                    print(" ", end="")
                for j in range(2 * i - 1):
                    print("*", end="")
                print()

        elif choice == '3':
            for i in range(1, rows + 1):
                for s in range(rows - i):
                    print(" ", end="")
                for j in range(i):
                    print("*", end="")
                print()

    elif choice == '4':
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        if end <= start:
            print("Error: The end of the range must be greater than the start.")
            continue

        total_sum = 0
        for num in range(start, end + 1):
            if num % 2 == 0:
                print(f"Number {num} is Even")
            else:
                print(f"Number {num} is Odd")
            
            total_sum += num

        print(f"Sum of all numbers from {start} to {end} is: {total_sum}")

    else:
        pass
        print("Invalid choice! Please select a valid option (1-5).")