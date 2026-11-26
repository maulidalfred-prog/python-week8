import random


# Tool 1: Number Guessing Game
def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("\nI am thinking of a number between 1 and 10.")

    while True:
        guess_text = input("Enter your guess (or q to return to menu): ")

        if guess_text.lower() == "q":
            print("Returning to main menu.")
            break

        if not guess_text.isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess_text)
        attempts += 1

        if guess < 1 or guess > 10:
            print("Choose a number between 1 and 10.")
        elif guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Correct! You won in {attempts} attempts.")
            break


# Tool 2: To-Do List
def todo_list():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ").strip()

            if task:
                tasks.append(task)
                print(f"Task '{task}' added successfully.")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if not tasks:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if not tasks:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                task_number = input("Enter task number to remove: ")

                if task_number.isdigit():
                    index = int(task_number) - 1

                    if 0 <= index < len(tasks):
                        removed = tasks.pop(index)
                        print(f"Task '{removed}' removed.")
                    else:
                        print("Invalid task number.")
                else:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to main menu.")
            break

        else:
            print("Invalid option. Please try again.")


# Tool 3: Simple Calculator
def simple_calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        first_number = float(input("Enter first number: "))
        second_number = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    operation = input("Enter your choice: ")

    if operation == "1":
        result = first_number + second_number
        print(f"Result: {result}")

    elif operation == "2":
        result = first_number - second_number
        print(f"Result: {result}")

    elif operation == "3":
        result = first_number * second_number
        print(f"Result: {result}")

    elif operation == "4":
        if second_number == 0:
            print("You cannot divide by zero.")
        else:
            result = first_number / second_number
            print(f"Result: {result}")

    else:
        print("Invalid operation.")


# Main program
def main():
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        print("\n=================================")
        print("       PERSONAL MINI-TOOLKIT")
        print("=================================")
        print("1. Number Guessing Game")
        print("2. To-Do List")
        print("3. Simple Calculator")
        print("4. Quit")
        print("=================================")

        choice = input("Choose a tool (1-4): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            simple_calculator()

        elif choice == "4":
            print("Thank you for using Personal Mini-Toolkit. Goodbye!")
            break

        else:
            print("Sorry, invalid choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()