
import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store tasks
FILE_NAME = "tasks.json"

# Load tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []

# Save tasks to JSON file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Refresh listbox
def update_listbox():
    task_listbox.delete(0, tk.END)

    for task in tasks:
        status = "✔" if task["completed"] else "✘"
        task_listbox.insert(tk.END, f"{status} {task['task']}")

# Add task
def add_task():
    task_name = task_entry.get().strip()

    if task_name == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    tasks.append({
        "task": task_name,
        "completed": False
    })

    save_tasks()
    update_listbox()
    task_entry.delete(0, tk.END)

# Mark task as completed
def complete_task():
    try:
        selected = task_listbox.curselection()[0]

        tasks[selected]["completed"] = True

        save_tasks()
        update_listbox()

    except IndexError:
        messagebox.showwarning(
            "Warning",
            "Please select a task."
        )

# Delete task
def delete_task():
    try:
        selected = task_listbox.curselection()[0]

        del tasks[selected]

        save_tasks()
        update_listbox()

    except IndexError:
        messagebox.showwarning(
            "Warning",
            "Please select a task."
        )

# Clear all tasks
def clear_tasks():
    confirm = messagebox.askyesno(
        "Confirm",
        "Delete all tasks?"
    )

    if confirm:
        tasks.clear()
        save_tasks()
        update_listbox()

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("To-Do List Application")
root.geometry("500x500")
root.resizable(False, False)

tasks = load_tasks()

title_label = tk.Label(
    root,
    text="To-Do List",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

task_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 12)
)
task_entry.pack(pady=10)

add_button = tk.Button(
    root,
    text="Add Task",
    width=20,
    command=add_task
)
add_button.pack(pady=5)

task_listbox = tk.Listbox(
    root,
    width=55,
    height=15,
    font=("Arial", 11)
)
task_listbox.pack(pady=10)

complete_button = tk.Button(
    root,
    text="Mark Completed",
    width=20,
    command=complete_task
)
complete_button.pack(pady=5)

delete_button = tk.Button(
    root,
    text="Delete Task",
    width=20,
    command=delete_task
)
delete_button.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear All Tasks",
    width=20,
    command=clear_tasks
)
clear_button.pack(pady=5)

update_listbox()

root.mainloop()