import json
import os
import webbrowser

# ----------------------------
# File Handling
# ----------------------------

def load_data():
    if os.path.exists("workflows.json"):
        with open("workflows.json", "r") as f:
            return json.load(f)
    return {}

def save_data(workflows):
    with open("workflows.json", "w") as f:
        json.dump(workflows, f, indent=4)

# ----------------------------
# Core Features
# ----------------------------

def add_workflow(workflows):
    name = input("Enter workflow name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return workflows

    if name in workflows:
        print("Workflow already exists.")
        return workflows

    workflows[name] = []

    while True:
        url = input("Enter URL (or 'done'): ").strip()
        if url.lower() == "done":
            break
        workflows[name].append(url)

    save_data(workflows)
    print("Workflow added.")
    return workflows


def view_workflows(workflows):
    if not workflows:
        print("No workflows found.")
        return

    for name in workflows:
        print(f"\n{name}:")
        for url in workflows[name]:
            print(f" - {url}")


def launch_workflow(workflows):
    if not workflows:
        print("No workflows available.")
        return workflows

    names = list(workflows.keys())

    print("\nAvailable Workflows:")
    for i, name in enumerate(names, start=1):
        print(f"{i}. {name} ({len(workflows[name])} URLs)")

    try:
        choice = int(input("Select workflow: "))
        if 1 <= choice <= len(names):
            selected = names[choice - 1]
            print(f"Launching '{selected}'...")

            for url in workflows[selected]:
                webbrowser.open(url)
        else:
            print("Invalid selection.")
    except ValueError:
        print("Enter a valid number.")

    return workflows


def edit_workflow(workflows):
    if not workflows:
        print("No workflows available.")
        return workflows

    names = list(workflows.keys())

    print("\nAvailable Workflows:")
    for i, name in enumerate(names, start=1):
        print(f"{i}. {name}")

    try:
        choice = int(input("Select workflow: "))
        if 1 <= choice <= len(names):
            selected = names[choice - 1]

            while True:
                print(f"\nEditing: {selected}")
                for url in workflows[selected]:
                    print(f" - {url}")

                print("\n1. Add URL")
                print("2. Remove URL")
                print("3. Back")

                sub = input("Choose: ")

                if sub == "1":
                    url = input("Enter URL: ")
                    workflows[selected].append(url)
                    save_data(workflows)
                    print("Added.")

                elif sub == "2":
                    url = input("Enter URL to remove: ")
                    if url in workflows[selected]:
                        workflows[selected].remove(url)
                        save_data(workflows)
                        print("Removed.")
                    else:
                        print("Not found.")

                elif sub == "3":
                    break

                else:
                    print("Invalid choice.")
        else:
            print("Invalid selection.")

    except ValueError:
        print("Enter a valid number.")

    return workflows


def delete_workflow(workflows):
    if not workflows:
        print("No workflows available.")
        return workflows

    names = list(workflows.keys())

    print("\nAvailable Workflows:")
    for i, name in enumerate(names, start=1):
        print(f"{i}. {name}")

    try:
        choice = int(input("Select workflow to delete: "))

        if 1 <= choice <= len(names):
            selected = names[choice - 1]

            confirm = input(f"Delete '{selected}'? (y/n): ")
            if confirm.lower() == "y":
                del workflows[selected]
                save_data(workflows)
                print("Deleted.")
            else:
                print("Cancelled.")
        else:
            print("Invalid selection.")

    except ValueError:
        print("Enter a valid number.")

    return workflows


def rename_workflow(workflows):
    if not workflows:
        print("No workflows available.")
        return workflows

    names = list(workflows.keys())

    print("\nAvailable Workflows:")
    for i, name in enumerate(names, start=1):
        print(f"{i}. {name}")

    try:
        choice = int(input("Select workflow to rename: "))

        if 1 <= choice <= len(names):
            old_name = names[choice - 1]
            new_name = input("Enter new name: ").strip()

            if not new_name:
                print("Name cannot be empty.")
            elif new_name in workflows:
                print("Name already exists.")
            else:
                workflows[new_name] = workflows.pop(old_name)
                save_data(workflows)
                print("Renamed successfully.")
        else:
            print("Invalid selection.")

    except ValueError:
        print("Enter a valid number.")

    return workflows


def search_workflows(workflows):
    keyword = input("Enter keyword: ").lower()
    found = False

    for name in workflows:
        if keyword in name.lower():
            print(f"\nWorkflow: {name}")
            found = True

        for url in workflows[name]:
            if keyword in url.lower():
                print(f"{name} → {url}")
                found = True

    if not found:
        print("No match found.")

    return workflows

# ----------------------------
# Main Program
# ----------------------------

def main():
    workflows = load_data()

    while True:
        print("\n--- AutoFlow Menu ---")
        print("1. Add Workflow")
        print("2. View Workflows")
        print("3. Launch Workflow")
        print("4. Edit Workflow")
        print("5. Delete Workflow")
        print("6. Rename Workflow")
        print("7. Search")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            workflows = add_workflow(workflows)

        elif choice == "2":
            view_workflows(workflows)

        elif choice == "3":
            workflows = launch_workflow(workflows)

        elif choice == "4":
            workflows = edit_workflow(workflows)

        elif choice == "5":
            workflows = delete_workflow(workflows)

        elif choice == "6":
            workflows = rename_workflow(workflows)

        elif choice == "7":
            workflows = search_workflows(workflows)

        elif choice == "8":
            print("Exiting AutoFlow...")
            break

        else:
            print("Invalid choice.")

# Run program
if __name__ == "__main__":
    main()