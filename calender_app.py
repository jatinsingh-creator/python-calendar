import calendar

print("===== Python Calendar =====")

year = int(input("Enter Year: "))
month = int(input("Enter Month (1-12): "))

print("\n")
print(calendar.month(year, month))
import calendar

while True:
    print("\n===== Calendar App =====")
    print("1. View Month")
    print("2. View Whole Year")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        year = int(input("Enter year: "))
        month = int(input("Enter month: "))
        print(calendar.month(year, month))

    elif choice == "2":
        year = int(input("Enter year: "))
        print(calendar.calendar(year))

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")