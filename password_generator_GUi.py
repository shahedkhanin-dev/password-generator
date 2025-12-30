import tkinter as tk
from tkinter import messagebox
import secrets
import string

# -------- PASSWORD LOGIC -------- #
def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Password length must be a number.")
        return
    
    if length < 4:
        messagebox.showerror("Error","Password length must be at least 4.")
        return
    
    char_pool = []
    password_chars = []


    if upper_var.get():
        char_pool.append(string.ascii_uppercase)
        password_chars.append(secrets.choice(string.ascii_uppercase))
    if lower_var.get():
        char_pool.append(string.ascii_lowercase)
        password_chars.append(secrets.choice(string.ascii_lowercase))
    
    if digit_var.get(): 
        char_pool.append(string.digits)
        password_chars.append(secrets.choice(string.digits))

    if symbol_var.get():
        char_pool.append(string.punctuation)
        password_chars.append(secrets.choice(string.punctuation))

    if not char_pool:
        messagebox.showerror("Error", "Select at least one character type")
        return

    all_chars = ''.join(char_pool)

    while len(password_chars) < length:
        password_chars.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password_chars)

    password = ''.join(password_chars)
    result_entry.delete(0, tk.END)
    result_entry.insert(0, password)


# -------- GUI SETUP --------
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("420x420")
root.resizable(False, False)

tk.Label(root, text="🔐 Password Generator", font=("Arial", 18)).pack(pady=10)

# Password length
tk.Label(root, text="Password Length").pack()
length_entry = tk.Entry(root, width=20)
length_entry.pack(pady=5)

# Checkboxes
upper_var = tk.BooleanVar()
lower_var = tk.BooleanVar()
digit_var = tk.BooleanVar()
symbol_var = tk.BooleanVar()

tk.Checkbutton(root, text="Include Uppercase Letters", variable=upper_var).pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Include Lowercase Letters", variable=lower_var).pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Include Numbers", variable=digit_var).pack(anchor="w", padx=80)
tk.Checkbutton(root, text="Include Symbols", variable=symbol_var).pack(anchor="w", padx=80)

# Generate button
tk.Button(root, text="Generate Password", width=25, command=generate_password).pack(pady=15)

# Result
tk.Label(root, text="Generated Password").pack()
result_entry = tk.Entry(root, width=35, font=("Arial", 12))
result_entry.pack(pady=5)

# Exit
tk.Button(root, text="Exit", width=15, command=root.destroy).pack(pady=15)

# Run app
root.mainloop()