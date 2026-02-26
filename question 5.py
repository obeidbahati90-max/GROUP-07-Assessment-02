while True:
    print("\nUnit Converter Menu")
    print("1. Convert cm to m")
    print("2. Convert m to cm")
    print("3. Quit")
    choice = int(input("Enter your choice: "))
    if choice == 3:
        print("Exiting program...")
        break
    if choice == 1:
        cm = float(input("Enter value in cm: "))
        meters = cm / 100
        print("Converted value:", meters, "m")
    elif choice == 2:
        meters = float(input("Enter value in meters: "))
        cm = meters * 100
        print("Converted value:", cm, "cm")
    else:
        print("Invalid choice")