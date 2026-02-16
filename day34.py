# GUI todo list

import tkinter as tk
from tkinter import messagebox
import os

# ask file directory import
from tkinter import filedialog


# Main window
root = tk.Tk()
root.title("My First GUI")
root.geometry("400x600")
root.configure(bg="#ab9580")

# variables
priority_var = tk.StringVar(root)
priority_var.set("Medium")  # Default value

# functions


def add_task():
    task = task_entry.get()
    priority = priority_var.get()
    if task:
        formatted_task = f"[{priority}] {task}"
        task_listbox.insert(tk.END, formatted_task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task.")


def del_task():
    selected_task = task_listbox.curselection()
    if selected_task:
        task_listbox.delete(selected_task)
    else:
        messagebox.showwarning("Warning", "Please select a task.")


def clear_all_tasks():
    task_listbox.delete(0, tk.END)

def save_tasks():
    tasks = task_listbox.get(0, tk.END)
    
    # Check if there are tasks to save first
    if not tasks:
        messagebox.showwarning("Warning", "No tasks to save.")
        return
    
    # Ask user for file path
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        title="Save Tasks As"
    )
    
    # Check if user cancelled the dialog (returns empty string or None)
    if not file_path:  # This handles both None and empty string
        messagebox.showinfo("Information", "Save operation cancelled.")
        return
    
    try:
        # Validate file path
        if not file_path.strip():
            messagebox.showerror("Error", "Invalid file path provided.")
            return
            
        # Create directory if it doesn't exist
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        # Write tasks to file with proper encoding
        with open(file_path, "w", encoding='utf-8') as f:
            for task in tasks:
                # Remove any leading/trailing whitespace and ensure consistent formatting
                cleaned_task = task.strip()
                if cleaned_task:  # Skip empty tasks
                    f.write(cleaned_task + "\n")
        
        messagebox.showinfo("Success", f"Tasks saved successfully to:\n{file_path}")
        
    except PermissionError:
        messagebox.showerror("Permission Error", 
                           f"You don't have permission to write to:\n{file_path}\n\nTry saving to a different location.")
    except FileNotFoundError:
        messagebox.showerror("File Not Found", 
                           f"The directory path doesn't exist:\n{os.path.dirname(file_path)}")
    except OSError as e:
        messagebox.showerror("System Error", 
                           f"An operating system error occurred:\n{str(e)}")
    except Exception as e:
        messagebox.showerror("Unexpected Error", 
                           f"An unexpected error occurred while saving:\n{str(e)}\n\nPlease try again.")


# def save_tasks():
#     tasks = task_listbox.get(0, tk.END)
#     # file_path = os.path.join(os.path.dirname(__file__), "tasks.txt")
#     # print(file_path)
#     # ask user for file path
#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".txt",
#         filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
#     )
#     print(file_path)
#     try:
#         if file_path != "":
#             with open(file_path, "w") as f:
#                 if tasks:
#                     for task in tasks:
#                         f.write(task + "\n")
#                 messagebox.showinfo("Success", "Tasks saved successfully.")
#         else:
#             messagebox.showwarning("Warning", "No tasks to save.")
#     except Exception as e:
#         messagebox.showerror("Error", f"An error occurred: {str(e)}")


# Title label
title_label = tk.Label(root, text="My todo list app", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

# Task entry
task_entry = tk.Entry(root, font=("Arial", 12), width=30)
task_entry.pack(pady=5)

# Priority selection
priority_frame = tk.Frame(root, bg="#ab9580")
priority_frame.pack(pady=5)

priority_label = tk.Label(
    priority_frame, text="Priority:", font=("Arial", 10), bg="#ab9580"
)
priority_label.pack(side=tk.LEFT, padx=5)

priority_menu = tk.OptionMenu(priority_frame, priority_var, "Low", "Medium", "High")
priority_menu.config(font=("Arial", 10), width=10)
priority_menu.pack(side=tk.LEFT)

# Buttons frame
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

# Add button
add_btn = tk.Button(
    btn_frame,
    text="Add Task",
    command=add_task,
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
)
add_btn.pack(side=tk.LEFT, padx=5)

# Delete button
del_btn = tk.Button(
    btn_frame,
    text="Delete Task",
    command=del_task,
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
)
del_btn.pack(side=tk.LEFT, padx=5)

# Clear button
clear_btn = tk.Button(
    btn_frame,
    text="Clear All Tasks",
    command=clear_all_tasks,
    font=("Arial", 12),
    bg="#ff9800",
    fg="white",
)
clear_btn.pack(side=tk.LEFT, padx=5)

# Task listbox with scrollbar
scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(
    root, font=("Arial", 12), width=30, yscrollcommand=scrollbar.set
)
task_listbox.pack(pady=10)

scrollbar.config(command=task_listbox.yview)

exit_btn = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
)
exit_btn.pack(pady=10)

# save tasks button
save_btn = tk.Button(
    root,
    text="Save Tasks",
    command=save_tasks,
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
)
save_btn.pack(pady=10)

# Start the application
root.mainloop()


