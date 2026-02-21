import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
from models.task import Task
from models.priority_task import PriorityTask
from core.task_manager import TaskManager
from core.file_handler import FileHandler

FILE_NAME = "tasks.json"
file_handler = FileHandler(FILE_NAME)
manager = TaskManager()

# Load tasks
for task in file_handler.load():
    manager.add_task(task)


def refresh_list():
    listbox.delete(0, tk.END)
    sorted_tasks = manager.get_tasks_sorted_by_deadline()
    for task in sorted_tasks:
        listbox.insert(tk.END, task.display())


def add_task():
    tid = id_entry.get().strip()
    name = name_entry.get().strip()
    deadline = deadline_entry.get().strip()
    priority = priority_combo.get()

    if not tid or not name or not deadline:
        messagebox.showwarning("Warning", "All fields are required")
        return

    if manager.find_task(tid):
        messagebox.showwarning("Error", "Task ID already exists")
        return

    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        messagebox.showwarning("Error", "Deadline must be YYYY-MM-DD")
        return

    task = Task(tid, name, deadline) if priority == "Normal" \
        else PriorityTask(tid, name, deadline, priority)

    manager.add_task(task)
    refresh_list()
    clear_entries()


def clear_entries():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)
    priority_combo.set("Normal")


def get_selected_task():
    selection = listbox.curselection()
    if not selection:
        return None
    sorted_tasks = manager.get_tasks_sorted_by_deadline()
    return sorted_tasks[selection[0]]


def mark_completed():
    task = get_selected_task()
    if not task:
        messagebox.showwarning("Warning", "Select a task first")
        return

    task.mark_completed()
    messagebox.showinfo("Success", "Task marked completed")
    refresh_list()


def delete_task():
    task = get_selected_task()
    if not task:
        messagebox.showwarning("Warning", "Select a task first")
        return

    manager.delete_task(task.get_id())
    messagebox.showinfo("Success", "Task deleted")
    refresh_list()


def on_closing():
    file_handler.save(manager.get_all_tasks())
    root.destroy()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Academic Coursework Planner – GUI Version")
root.geometry("850x650")
root.protocol("WM_DELETE_WINDOW", on_closing)

input_frame = tk.Frame(root)
input_frame.pack(pady=15)

tk.Label(input_frame, text="Task ID").grid(row=0, column=0)
id_entry = tk.Entry(input_frame, width=40)
id_entry.grid(row=0, column=1)

tk.Label(input_frame, text="Task Name").grid(row=1, column=0)
name_entry = tk.Entry(input_frame, width=40)
name_entry.grid(row=1, column=1)

tk.Label(input_frame, text="Deadline (YYYY-MM-DD)").grid(row=2, column=0)
deadline_entry = tk.Entry(input_frame, width=40)
deadline_entry.grid(row=2, column=1)

tk.Label(input_frame, text="Priority").grid(row=3, column=0)
priority_combo = ttk.Combobox(
    input_frame,
    values=["Normal", "High", "Medium", "Low"],
    state="readonly",
    width=37
)
priority_combo.set("Normal")
priority_combo.grid(row=3, column=1)

tk.Button(input_frame, text="Add Task", command=add_task).grid(
    row=4, column=0, columnspan=2, pady=10
)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Mark Completed", command=mark_completed).pack(side=tk.LEFT, padx=10)
tk.Button(btn_frame, text="Delete Task", command=delete_task).pack(side=tk.LEFT, padx=10)

listbox = tk.Listbox(root, width=110, height=20, font=("Courier", 11))
listbox.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

refresh_list()
root.mainloop()