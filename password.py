import tkinter as tk
import re

def check_password_strength(password):
    """Checks the strength of a password and returns a rating and color."""
    length = len(password)
    has_lower = bool(re.search(r'[a-z]', password))
    has_upper = bool(re.search(r'[A-Z]', password))
    has_digit = bool(re.search(r'[0-9]', password))
    has_special = bool(re.search(r'[^a-zA-Z0-9]', password))

    char_types = sum([has_lower, has_upper, has_digit, has_special])

    if not password:
        return "", "black"  # No text, no strength

    if length >= 12 and char_types >= 4:
        return "Strong", "green"
    elif length >= 8 and char_types >= 3:
        return "Hard", "#E69900" # Darker Orange
    else:
        return "Easy", "red"

def update_check_label(label, condition, text):
    """Updates a label with a check or cross based on a condition."""
    if condition:
        label.config(text=f"✓ {text}", fg="green")
    else:
        label.config(text=f"✗ {text}", fg="red")

def on_password_change(*args):
    """Callback function for when the password entry changes."""
    password = password_var.get()
    
    # --- Update main strength label ---
    strength, color = check_password_strength(password)
    if strength:
        strength_label.config(text=f"Strength: {strength}", fg=color)
    else:
        # Reset label when input is empty
        strength_label.config(text="Strength: ", fg="black")

    # --- Update criteria checklist ---
    update_check_label(len_label, len(password) >= 8, "At least 8 characters")
    update_check_label(lower_label, re.search(r'[a-z]', password), "Contains lowercase (a-z)")
    update_check_label(upper_label, re.search(r'[A-Z]', password), "Contains uppercase (A-Z)")
    update_check_label(digit_label, re.search(r'[0-9]', password), "Contains numbers (0-9)")
    update_check_label(special_label, re.search(r'[^a-zA-Z0-9]', password), "Contains special chars (!@#)")

# --- GUI Setup ---
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x350") # Increased height for new labels
root.resizable(False, False)

# Center the window on the screen
window_width = 400
window_height = 350 # Increased height
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
center_x = int(screen_width / 2 - window_width / 2)
center_y = int(screen_height / 2 - window_height / 2)
root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')

# --- Widgets ---
# Password Label and Entry
password_label = tk.Label(root, text="Enter Password:", font=("Helvetica", 10))
password_label.pack(pady=(15, 5))

password_var = tk.StringVar()
password_var.trace_add("write", on_password_change)

password_entry = tk.Entry(root, textvariable=password_var, show="*", width=40, font=("Helvetica", 10))
password_entry.pack(pady=5, padx=20)
password_entry.focus() # Set focus to the entry field on start

# Strength Display Label
strength_label = tk.Label(root, text="Strength: ", font=("Helvetica", 12, "bold"))
strength_label.pack(pady=15)

# --- Criteria Checklist Frame ---
criteria_frame = tk.Frame(root)
criteria_frame.pack(pady=5, padx=20, anchor="w")

len_label = tk.Label(criteria_frame, text="✗ At least 8 characters", fg="red", font=("Helvetica", 9))
len_label.pack(anchor="w", pady=2)

lower_label = tk.Label(criteria_frame, text="✗ Contains lowercase (a-z)", fg="red", font=("Helvetica", 9))
lower_label.pack(anchor="w", pady=2)

upper_label = tk.Label(criteria_frame, text="✗ Contains uppercase (A-Z)", fg="red", font=("Helvetica", 9))
upper_label.pack(anchor="w", pady=2)

digit_label = tk.Label(criteria_frame, text="✗ Contains numbers (0-9)", fg="red", font=("Helvetica", 9))
digit_label.pack(anchor="w", pady=2)

special_label = tk.Label(criteria_frame, text="✗ Contains special chars (!@#)", fg="red", font=("Helvetica", 9))
special_label.pack(anchor="w", pady=2)

# Initialize checklist for empty password
on_password_change()

# Start the main event loop
root.mainloop()
