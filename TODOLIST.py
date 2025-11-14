import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3 as sql

def add_task():
    task_string = task_field.get()
    if not task_string.strip():
        messagebox.showinfo('Error', 'Task field is empty.')
    else:
        tasks.append(task_string)
        the_cursor.execute('INSERT INTO tasks VALUES (?)', (task_string,))
        the_connection.commit()
        list_update()
        task_field.delete(0, 'end')

def list_update():
    task_listbox.delete(0, 'end')
    for task in tasks:
        task_listbox.insert('end', task)

def delete_task():
    try:
        selected = task_listbox.get(task_listbox.curselection())
        tasks.remove(selected)
        the_cursor.execute('DELETE FROM tasks WHERE title = ?', (selected,))
        the_connection.commit()
        list_update()
    except tk.TclError:
        messagebox.showinfo('Error', 'No task selected.')

def delete_all_tasks():
    if messagebox.askyesno('Delete All', 'Are you sure you want to delete all tasks?'):
        tasks.clear()
        the_cursor.execute('DELETE FROM tasks')
        the_connection.commit()
        list_update()

def close():
    guiWindow.destroy()

def retrieve_database():
    tasks.clear()
    for row in the_cursor.execute('SELECT title FROM tasks'):
        tasks.append(row[0])

# GUI Setup
guiWindow = tk.Tk()
guiWindow.title("To-Do List Manager - JOSEPH")
guiWindow.geometry("520x460+750+250")
guiWindow.resizable(False, False)
guiWindow.configure(bg="#F0F8FF")  # Alice Blue

# Database Setup
the_connection = sql.connect('listOfTasks.db')
the_cursor = the_connection.cursor()
the_cursor.execute('CREATE TABLE IF NOT EXISTS tasks (title TEXT)')

tasks = []

# Frames
header_frame = tk.Frame(guiWindow, bg="#4682B4")  # Steel Blue
functions_frame = tk.Frame(guiWindow, bg="#B0C4DE")  # Light Steel Blue
listbox_frame = tk.Frame(guiWindow, bg="#B0C4DE")

header_frame.pack(fill="both")
functions_frame.pack(side="left", expand=True, fill="both")
listbox_frame.pack(side="right", expand=True, fill="both")

# Header
header_label = tk.Label(
    header_frame,
    text="📝 To-Do List",
    font=("Verdana", 24, "bold"),
    bg="#4682B4",
    fg="#FFFFFF"
)
header_label.pack(pady=15)

# Task Entry
task_label = tk.Label(
    functions_frame,
    text="Enter Task:",
    font=("Verdana", 12),
    bg="#B0C4DE",
    fg="#000000"
)
task_label.place(x=30, y=40)

task_field = tk.Entry(
    functions_frame,
    font=("Consolas", 12),
    width=22,
    bg="#FFFFFF",
    fg="#000000"
)
task_field.place(x=30, y=70)

# Buttons
ttk.Style().configure("TButton", padding=6, relief="flat", background="#4682B4")

add_button = ttk.Button(functions_frame, text="Add Task", width=22, command=add_task)
del_button = ttk.Button(functions_frame, text="Delete Task", width=22, command=delete_task)
del_all_button = ttk.Button(functions_frame, text="Delete All", width=22, command=delete_all_tasks)
exit_button = ttk.Button(functions_frame, text="Exit", width=22, command=close)

add_button.place(x=30, y=110)
del_button.place(x=30, y=150)
del_all_button.place(x=30, y=190)
exit_button.place(x=30, y=230)

# Listbox
task_listbox = tk.Listbox(
    listbox_frame,
    width=30,
    height=15,
    selectmode='SINGLE',
    bg="#FFFFFF",
    fg="#000000",
    selectbackground="#4682B4",
    selectforeground="#FFFFFF",
    font=("Consolas", 11)
)
task_listbox.place(x=20, y=20)

# Scrollbar
scrollbar = tk.Scrollbar(listbox_frame)
scrollbar.place(x=300, y=20, height=245)
task_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=task_listbox.yview)

# Load tasks
retrieve_database()
list_update()

guiWindow.mainloop()
the_connection.commit()
the_cursor.close()

