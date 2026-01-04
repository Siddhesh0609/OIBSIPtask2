import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

def generate_password():
    chars = ""
    password = []

    if upper_var.get():
        chars += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))
    if lower_var.get():
        chars += string.ascii_lowercase
        password.append(random.choice(string.ascii_lowercase))
    if number_var.get():
        chars += string.digits
        password.append(random.choice(string.digits))
    if symbol_var.get():
        chars += string.punctuation
        password.append(random.choice(string.punctuation))

    if not chars:
        messagebox.showerror("Error", "Select at least one character type")
        return

    length = length_slider.get()

    for _ in range(length - len(password)):
        password.append(random.choice(chars))

    random.shuffle(password)
    final = "".join(password)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, final)

    update_strength(final)

def update_strength(pwd):
    score = 0
    if len(pwd) >= 8: score += 1
    if any(c.isupper() for c in pwd): score += 1
    if any(c.isdigit() for c in pwd): score += 1
    if any(c in string.punctuation for c in pwd): score += 1

    if score <= 1:
        strength = "Weak"
        color = "red"
        value = 25
    elif score == 2:
        strength = "Medium"
        color = "orange"
        value = 60
    else:
        strength = "Strong"
        color = "green"
        value = 100

    strength_label.config(text=strength, fg=color)
    strength_bar["value"] = value

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

def update_length_label(val):
    length_label.config(text=f"Password Length: {int(float(val))}")

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Password Generator")
root.geometry("600x450")
root.configure(bg="#F4F6F8")
root.resizable(False, False)

card = tk.Frame(root, bg="white")
card.place(relx=0.5, rely=0.5, anchor="center", width=520, height=400)

tk.Label(card, text="🔐 Password Generator",
         font=("Segoe UI", 20, "bold"),
         bg="white").pack(pady=15)

# Password display
password_frame = tk.Frame(card, bg="white")
password_frame.pack(pady=10)

password_entry = tk.Entry(password_frame, font=("Segoe UI", 14), width=28, justify="center")
password_entry.grid(row=0, column=0, padx=5)

tk.Button(
    password_frame,
    text="Regenerate",
    font=("Segoe UI", 10, "bold"),
    bg="#E0E0E0",
    bd=0,
    padx=10,
    command=generate_password
).grid(row=0, column=1, padx=6)

tk.Button(
    password_frame,
    text="Copy",
    font=("Segoe UI", 10, "bold"),
    bg="#FF5252",
    fg="white",
    bd=0,
    padx=12,
    command=copy_password
).grid(row=0, column=2, padx=6)

# Strength bar
strength_bar = ttk.Progressbar(card, length=400, maximum=100)
strength_bar.pack(pady=5)

strength_label = tk.Label(card, text="", font=("Segoe UI", 10, "bold"), bg="white")
strength_label.pack()

# Slider
length_label = tk.Label(card, text="Password Length: 12", bg="white")
length_label.pack(pady=5)

length_slider = tk.Scale(card, from_=6, to=20, orient="horizontal",
                          bg="white", command=update_length_label)
length_slider.set(12)
length_slider.pack()

# Options
options = tk.Frame(card, bg="white")
options.pack(pady=10)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(options, text="Uppercase", variable=upper_var, bg="white").grid(row=0, column=0, padx=10)
tk.Checkbutton(options, text="Lowercase", variable=lower_var, bg="white").grid(row=0, column=1, padx=10)
tk.Checkbutton(options, text="Numbers", variable=number_var, bg="white").grid(row=0, column=2, padx=10)
tk.Checkbutton(options, text="Symbols", variable=symbol_var, bg="white").grid(row=0, column=3, padx=10)

# Generate button
tk.Button(card,
          text="Generate Password",
          font=("Segoe UI", 12, "bold"),
          bg="#2ECC71",
          fg="white",
          bd=0,
          width=25,
          command=generate_password).pack(pady=15)

generate_password()
root.mainloop()
