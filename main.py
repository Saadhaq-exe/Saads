"""Student Toolkit command-line program."""

def gpa_calculator():
    print("\nGPA Calculator")
    count = int(input("Number of courses: "))
    total_points = 0.0
    total_credits = 0.0
    for index in range(1, count + 1):
        grade_points = float(input(f"Course {index} grade points (0-4): "))
        credits = float(input(f"Course {index} credit hours: "))
        total_points += grade_points * credits
        total_credits += credits
    print(f"GPA: {total_points / total_credits:.2f}" if total_credits else "No credits entered.")

def unit_converter():
    print("\nKilometres to miles")
    kilometres = float(input("Kilometres: "))
    print(f"Miles: {kilometres * 0.621371:.2f}")

def todo_list():
    print("\nTo-Do List")
    tasks = input("Enter tasks separated by commas: ").split(",")
    for number, task in enumerate((task.strip() for task in tasks if task.strip()), 1):
        print(f"{number}. {task}")

def main():
    while True:
        print("\nStudent Toolkit")
        print("1. GPA calculator")
        print("2. Unit converter")
        print("3. To-do list")
        print("4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1": gpa_calculator()
        elif choice == "2": unit_converter()
        elif choice == "3": todo_list()
        elif choice == "4": print("Goodbye."); break
        else: print("Choose 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
