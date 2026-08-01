import json
import os


FILE_NAME = "todo.json"


def load_todos():
    """Load todos from JSON file."""
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_todos(todos):
    """Save todos to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(todos, file, indent=4)


def show_todos(todos):
    if not todos:
        print("\nNo todos found.\n")
        return

    print("\nYour Todos:")
    for index, todo in enumerate(todos, start=1):
        print(f"{index}. {todo}")
    print()


def add_todo(todos):
    task = input("Enter new todo: ")
    todos.append(task)
    save_todos(todos)
    print("Todo added successfully!\n")


def delete_todo(todos):
    show_todos(todos)

    if not todos:
        return

    try:
        number = int(input("Enter todo number to delete: "))
        deleted = todos.pop(number - 1)
        save_todos(todos)
        print(f'"{deleted}" deleted successfully.\n')
    except (ValueError, IndexError):
        print("Invalid selection.\n")


def main():
    todos = load_todos()

    while True:
        print("===== TODO APP =====")
        print("1. View Todos")
        print("2. Add Todo")
        print("3. Delete Todo")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            show_todos(todos)

        elif choice == "2":
            add_todo(todos)

        elif choice == "3":
            delete_todo(todos)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()