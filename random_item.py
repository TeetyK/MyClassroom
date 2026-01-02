import tkinter as tk
import random

# --- Configuration ---
# You can change the items in this list
ITEM_LIST = [
    "ข้าวผัด",
    "ข้าวไข่เจียว",
    "อดข้าว ..",
    "ข้าวแกงใต้",
    "ข้าวเหนียวหมูปิ้ง",
    "ข้าวกะเพราไก่ไข่ดาว",
    "Lorem",
    "ทดสอบ",
    "หวย ออก พอดี"
]

def center_window():
    """Centers the main window on the screen."""
    window_width = 600
    window_height = 400
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    center_x = int(screen_width / 2 - window_width / 2)
    center_y = int(screen_height / 2 - window_height / 2)
    root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')

def run_animation(step, initial_delay, winner):
    """Runs the slot machine animation."""
    total_steps = 40  # Total animation steps

    if step < total_steps:
        # Pick a random item to display for the animation frame
        display_item = random.choice(ITEM_LIST)
        display_label.config(text=display_item)

        # Calculate the delay - starts fast, gets slower
        delay = initial_delay + int(step * (step / 2))
        
        # Schedule the next frame
        root.after(delay, run_animation, step + 1, initial_delay, winner)
    else:
        # --- Animation finished ---
        # Show the final winner
        display_label.config(text=winner, fg="#B8860B")  # Gold-like color
        result_label.config(text=f"ยินดีด้วย! คุณได้รับ: {winner}")
        
        # Re-enable the button
        random_button.config(state=tk.NORMAL, text="สุ่มอีกครั้ง")

def start_randomization():
    """Starts the randomization process."""
    # Disable button to prevent multiple clicks
    random_button.config(state=tk.DISABLED, text="กำลังสุ่ม...")
    result_label.config(text="")
    display_label.config(fg="black")

    # Pre-determine the winner
    winner = random.choice(ITEM_LIST)
    
    # Start the animation loop
    run_animation(0, initial_delay=30, winner=winner)

# --- Main Application Setup ---
root = tk.Tk()
root.title("โปรแกรมสุ่มของรางวัล")
root.geometry("600x400")
root.resizable(False, False)

# Center the window
center_window()

# --- Widgets ---
# Label to display the item being randomized
display_label = tk.Label(root, text="พร้อมสุ่ม!", font=("Helvetica", 40, "bold"), wraplength=550)
display_label.pack(pady=50, expand=True)

# Button to start randomization
random_button = tk.Button(root, text="เริ่มสุ่ม!", font=("Helvetica", 20), command=start_randomization)
random_button.pack(pady=20)

# Label to show the final result
result_label = tk.Label(root, text="", font=("Helvetica", 16, "italic"))
result_label.pack(pady=10)

# Start the main event loop
root.mainloop()
