# ------------------------------------------
# Project Title : Random Password Generator
# Author        : Abhinav Singh
# Branch        : B.E. - CSE
# Section       : 602-B
# UID           : 24BCS10148
# ------------------------------------------

import tkinter as tk
from tkinter import messagebox
import random
import string
import pyperclip  # for copying password to clipboard

# ----------------------------
# Function: Generate Password
# ----------------------------
def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than zero!")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for length!")
        return

    complexity = complexity_var.get()
    
    if complexity == 1:
        characters = string.ascii_lowercase
    elif complexity == 2:
        characters = string.ascii_letters + string.digits
    elif complexity == 3:
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        messagebox.showerror("Error", "Please select a complexity level!")
        return

    password = ''.join(random.choice(characters) for _ in range(length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# ----------------------------
# Function: Copy to Clipboard
# ----------------------------
def copy_to_clipboard():
    password = password_entry.get()
    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Warning", "No password to copy!")

# ----------------------------
# GUI Setup
# ----------------------------
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("420x380")
root.resizable(False, False)
root.config(bg="#1E1E1E")

# Title Label
title_label = tk.Label(
    root, 
    text="🔐 Random Password Generator", 
    font=("Arial", 16, "bold"), 
    bg="#1E1E1E", 
    fg="white"
)
title_label.pack(pady=10)

# Password Length Input
tk.Label(root, text="Enter Password Length:", font=("Arial", 12), bg="#1E1E1E", fg="white").pack()
length_entry = tk.Entry(root, font=("Arial", 12), justify="center")
length_entry.pack(pady=5)

# Complexity Options
tk.Label(root, text="Select Complexity Level:", font=("Arial", 12), bg="#1E1E1E", fg="white").pack()
complexity_var = tk.IntVar()

tk.Radiobutton(root, text="Low (only lowercase letters)", variable=complexity_var, value=1, 
               font=("Arial", 10), bg="#1E1E1E", fg="white", selectcolor="#333").pack()
tk.Radiobutton(root, text="Medium (letters + digits)", variable=complexity_var, value=2, 
               font=("Arial", 10), bg="#1E1E1E", fg="white", selectcolor="#333").pack()
tk.Radiobutton(root, text="High (letters + digits + symbols)", variable=complexity_var, value=3, 
               font=("Arial", 10), bg="#1E1E1E", fg="white", selectcolor="#333").pack()

# Buttons
tk.Button(root, text="Generate Password", command=generate_password, font=("Arial", 12, "bold"), 
          bg="#4CAF50", fg="white", width=22).pack(pady=10)
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, font=("Arial", 12, "bold"), 
          bg="#2196F3", fg="white", width=22).pack(pady=5)

# Output Section
tk.Label(root, text="Generated Password:", font=("Arial", 12), bg="#1E1E1E", fg="white").pack(pady=5)
password_entry = tk.Entry(root, font=("Arial", 12), justify="center", width=30)
password_entry.pack(pady=5)

# Footer Label
tk.Label(root, text="Developed by Abhinav Singh | B.E. CSE 205-B", font=("Arial", 9), bg="#1E1E1E", fg="gray").pack(side="bottom", pady=10)

root.mainloop()
