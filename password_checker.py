import tkinter as tk
from tkinter import ttk
import re

# Function to check password strength
def check_password_strength(event=None):
    password = entry.get()
    strength = 0

    # Criteria checks
    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[@$!%*?&]", password):
        strength += 1

    # Determine strength level
    if strength <= 2:
        result = "Weak ⚠️"
        color = "red"
        bar_value = 30
    elif strength == 3 or strength == 4:
        result = "Moderate 😐"
        color = "orange"
        bar_value = 65
    else:
        result = "Strong ✅"
        color = "green"
        bar_value = 100

    # Update result label and progress bar
    result_label.config(text=f"Password Strength: {result}", fg=color)
    strength_bar['value'] = bar_value
    style.configure("TProgressbar", troughcolor="#333", background=color)

# Function to toggle password visibility
def toggle_password():
    if entry.cget('show') == '':
        entry.config(show='*')
        toggle_btn.config(text='Show Password 👁️')
    else:
        entry.config(show='')
        toggle_btn.config(text='Hide Password 👁️‍🗨️')

# GUI Setup
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("450x320")
root.config(bg="#2b2d42")

# Title Label
title_label = tk.Label(root, text="🔒 Password Strength Checker",
                       font=("Arial", 16, "bold"),
                       bg="#2b2d42", fg="#edf2f4")
title_label.pack(pady=15)

# Password Entry
entry_label = tk.Label(root, text="Enter Password:",
                       font=("Arial", 12, "bold"),
                       bg="#2b2d42", fg="#edf2f4")
entry_label.pack(pady=5)

entry = tk.Entry(root, show="*", width=30, font=("Arial", 12),
                 relief="flat", bd=4, highlightbackground="#8d99ae", highlightcolor="#ef233c")
entry.pack(pady=5)

# Bind live typing event
entry.bind("<KeyRelease>", check_password_strength)

# Toggle password button
toggle_btn = tk.Button(root, text="Show Password 👁️",
                       command=toggle_password,
                       font=("Arial", 10, "bold"), bg="#8d99ae", fg="black", relief="flat", cursor="hand2")
toggle_btn.pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 13, "bold"), bg="#2b2d42")
result_label.pack(pady=10)

# Progress Bar for strength
style = ttk.Style()
style.theme_use('clam')
style.configure("TProgressbar", thickness=20, troughcolor="#333", background="red", bordercolor="#2b2d42")
strength_bar = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate", style="TProgressbar")
strength_bar.pack(pady=10)

root.mainloop()
