from models.task import Task
from models.priority_task import PriorityTask
from core.task_manager import TaskManager
from core.file_handler import FileHandler
from datetime import datetime

def main():
    FILE_NAME = "tasks.json"
    file_handler = FileHandler(FILE_NAME)
    manager = TaskManager()

    for task in file_handler.load():
        manager.add_task(task)

    while True:
        print("\n=== Academic Coursework Planner ===")
        print("1. Add Normal Task")
        print("2. Add Priority Task")
        print("3. Mark Completed")
        print("4. Delete Task")
        print("5. Display All (Sorted)")
        print("6. Save and Exit")

        choice = input("Choice: ").strip()

        if choice in ["1", "2"]:
            tid = input("Task ID: ").strip()
            if manager.find_task(tid):
                print("ID already exists.")
                continue

            name = input("Task Name: ").strip()
            deadline = input("Deadline (YYYY-MM-DD): ").strip()

            try:
                datetime.strptime(deadline, "%Y-%m-%d")
            except ValueError:
                print("Invalid date format.")
                continue

            if choice == "1":
                task = Task(tid, name, deadline)
            else:
                priority = input("Priority (High/Medium/Low/Normal): ").strip()
                if priority not in ["High", "Medium", "Low", "Normal"]:
                    priority = "Normal"
                task = PriorityTask(tid, name, deadline, priority)

            manager.add_task(task)
            print("Task added successfully.")

        elif choice == "3":
            tid = input("Task ID to mark completed: ").strip()
            if manager.mark_task_completed(tid):
                print("Task marked completed.")
            else:
                print("Task not found.")

        elif choice == "4":
            tid = input("Task ID to delete: ").strip()
            if manager.delete_task(tid):
                print("Task deleted.")
            else:
                print("Task not found.")

        elif choice == "5":
            tasks = manager.get_tasks_sorted_by_deadline()
            if not tasks:
                print("No tasks available.")
            else:
                print("\n--- Tasks Sorted by Deadline ---")
                for task in tasks:
                    print(task.display())

        elif choice == "6":
            file_handler.save(manager.get_all_tasks())
            print("Saved successfully. Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()