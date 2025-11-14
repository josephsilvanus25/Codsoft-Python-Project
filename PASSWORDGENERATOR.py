import tkinter as tk
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())
        complexity = complexity_var.get()

        chars = string.ascii_letters  # default: letters
        if complexity == "Medium":
            chars += string.digits
        elif complexity == "Strong":
            chars += string.digits + string.punctuation

        password = "".join(random.choice(chars) for _ in range(length))
        result_label.config(text=password)
    except ValueError:
        result_label.config(text="Enter a valid number!")

# Main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("500x300")
root.configure(bg="#2C3E50")

# Title
title_label = tk.Label(root, text="🔑 Random Password Generator", font=("Arial", 18, "bold"), bg="#2C3E50", fg="white")
title_label.pack(pady=10)

# Length input
length_frame = tk.Frame(root, bg="#2C3E50")
length_frame.pack(pady=10)
tk.Label(length_frame, text="Password Length:", font=("Arial", 14), bg="#2C3E50", fg="white").pack(side="left")
length_entry = tk.Entry(length_frame, font=("Arial", 14), width=5)
length_entry.pack(side="left", padx=10)

# Complexity options
complexity_var = tk.StringVar(value="Medium")
tk.Label(root, text="Select Complexity:", font=("Arial", 14), bg="#2C3E50", fg="white").pack(pady=5)
complexity_menu = tk.OptionMenu(root, complexity_var, "Low", "Medium", "Strong")
complexity_menu.config(font=("Arial", 12), bg="#34495E", fg="white", activebackground="#1ABC9C")
complexity_menu.pack(pady=5)

# Generate button
generate_btn = tk.Button(root, text="Generate Password", command=generate_password,
                         font=("Arial", 14), bg="#1ABC9C", fg="white", width=20)
generate_btn.pack(pady=15)

# Result label
result_label = tk.Label(root, text="", font=("Courier", 16, "bold"), bg="#2C3E50", fg="#F1C40F")
result_label.pack(pady=10)

root.mainloop()

