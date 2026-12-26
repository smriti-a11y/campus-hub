
def welcome():
    print("==========================")
    print("       CAMPUS HUB")
    print("==========================")
    print("Welcome to your Student Dashboard!")


def show_menu():
    print("\n1. My Profile")
    print("2. Study Resources")
    print("3. To-Do List")
    print("4. Exit")


welcome()
show_menu()

choice = input("\nEnter your choice (1-4): ")

if choice == "1":
    name = input("Enter your name: ")
    course = input("Enter your course: ")
    year = input("Enter your year: ")

    print("\n----- STUDENT PROFILE -----")
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)

elif choice == "2":
    print("\n----- STUDY RESOURCES -----")
    print("1. Python")
    print("2. Mathematics")
    print("3. Computer Science")
    print("4. English")

    subject = input("\nChoose a subject (1-4): ")

    if subject == "1":
        print("Python: Practice variables, loops and functions.")
    elif subject == "2":
        print("Mathematics: Practice algebra, matrices and probability.")
    elif subject == "3":
        print("Computer Science: Learn programming.")
    elif subject == "4":
        print("English: Practice grammar and communication.")
    else:
        print("Invalid subject choice.")

elif choice == "3":
    tasks = []

    print("\n----- STUDENT TO-DO LIST -----")
    n = int(input("How many tasks do you want to add? "))

    for i in range(n):
        task = input("Enter task: ")
        tasks.append(task)

    print("\nYour Tasks:")

    for i, task in enumerate(tasks, start=1):
        print(i, ".", task)

elif choice == "4":
    print("Thank you for using Campus Hub!")

else:
    print("Invalid choice. Please try again.")
