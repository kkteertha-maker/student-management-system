while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")

        file = open("students.txt", "a")
        file.write(f"Name: {name}, Roll: {roll}\n")
        file.close()

        print("✅ Student added successfully!")

    elif choice == "2":
        print("\nStudent Records:\n")
        file = open("students.txt", "r")
        print(file.read())
        file.close()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("❌ Invalid choice. Try again.")