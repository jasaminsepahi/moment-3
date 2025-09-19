while True:
    print("\n==== MENU ====")
    print("1. Say hello")
    print("2. Show numbers 1–5")
    print("3. Multiply two numbers")
    print("4. Quit")
    
    choice = int(input("Choose an option: "))

    if choice == 1:
        print("Hello!")
    elif choice == 2:
        for i in range(1, 6):
            print(i)
    elif choice == 3:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        result = num1 * num2
        print("The result of multiplication is:", result)
    elif choice == 4:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please choose a number between 1 and 4.")