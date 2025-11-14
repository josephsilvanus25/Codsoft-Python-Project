import tkinter as tk

# Main window setup
root = tk.Tk()
root.title("Python Calculator")
root.geometry("400x500")
root.resizable(False, False)
root.configure(bg="#2C3E50")

# Entry widget for display
display = tk.Entry(root, font=("Arial", 24), borderwidth=5, relief="ridge", justify="right", bg="#ECF0F1")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)

# Functionality
def click_button(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Button styling
btn_style = {
    "font": ("Arial", 18),
    "bg": "#34495E",
    "fg": "white",
    "activebackground": "#1ABC9C",
    "activeforeground": "white",
    "width": 5,
    "height": 2,
    "relief": "ridge",
    "bd": 2
}

# Button layout
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
]

for (text, row, col) in buttons:
    if text == "=":
        action = calculate
    else:
        action = lambda x=text: click_button(x)
    tk.Button(root, text=text, command=action, **btn_style).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(root, text="C", command=clear_display, **btn_style).grid(row=5, column=0, columnspan=4, sticky="we", padx=5, pady=10)

root.mainloop()

