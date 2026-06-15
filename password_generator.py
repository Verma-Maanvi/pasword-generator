import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    length = length_scale.get()

    chars = ""

    if upper_var.get():
        chars += string.ascii_uppercase

    if lower_var.get():
        chars += string.ascii_lowercase

    if number_var.get():
        chars += string.digits

    if symbol_var.get():
        chars += string.punctuation

    if not chars:
        messagebox.showwarning(
            "Warning",
            "Select at least one character type!"
        )
        return

    password = ''.join(random.choice(chars) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )

# Main Window
root = tk.Tk()
root.title("🔐 Password Generator")
root.geometry("500x400")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 20, "bold")
)
title.pack(pady=15)

# Length
tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12)
).pack()

length_scale = tk.Scale(
    root,
    from_=4,
    to=50,
    orient="horizontal"
)
length_scale.set(12)
length_scale.pack()

# Options
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(
    root,
    text="Uppercase Letters (A-Z)",
    variable=upper_var
).pack(anchor="w", padx=40)

tk.Checkbutton(
    root,
    text="Lowercase Letters (a-z)",
    variable=lower_var
).pack(anchor="w", padx=40)

tk.Checkbutton(
    root,
    text="Numbers (0-9)",
    variable=number_var
).pack(anchor="w", padx=40)

tk.Checkbutton(
    root,
    text="Symbols (!@#$%)",
    variable=symbol_var
).pack(anchor="w", padx=40)

# Generate Button
tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    command=generate_password
).pack(pady=15)

# Password Output
password_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=35,
    justify="center"
)
password_entry.pack(pady=10)

# Copy Button
tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12),
    command=copy_password
).pack()

root.mainloop()
