from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
# root = Tk()
# frm = ttk.Frame(root, padding=10)
# frm.grid()
# ttk.Label(frm, text="Hello! Python").grid(column=0, row=0)
# ttk.Button(frm, text="Exit", command=root.destroy).grid(column=0, row=1)
# root.mainloop()

# Add Window size 500*500, Title "GUI Window"
root = Tk()
root.title("GUI Window")
root.geometry("500x500")
frame = Frame(root)
frame.config(background = "Green")
# frame.pack(width=500, height=500, x=0,y=0)
frame.pack(fill="both", expand=True)
# button1 = Button(frame, text="Click here", width=100, height=5)
# button1.pack(padx=50, pady=50)
# button2 = Button(frame, text="Click here again", width=100, height=5)
# button2.pack(padx=100, pady=100)
image_path = r"F:\mini_project\1.jpg"
original_image = Image.open(image_path)
resized_image = original_image.resize((25,25), Image.Resampling.LANCZOS)
My_image = ImageTk.PhotoImage(resized_image)
button = Button(frame, image=My_image, text="Click here", width=200, 
height=50, compound="bottom", bg="white", foreground="blue") 
button.place(relx=0.5, y=80, anchor=CENTER)
# button.grid(column=0, row=1, padx=150, pady=50)
# message=Message(frame, text = "Pleace Click to Homepage", width=200, 
                #  anchor=W, bg="White")
# message.grid(column=0, row=0, padx=150, pady=100)
# message.config(font="tahoma 10 bold") # font

# My_label =Label(frame, text=" ข้อความที่ต้องการแสดง", width=200, height=50,bg="red")
# My_label.pack(padx=150, pady=100)
string_var = StringVar(value="TEXT DISABLED")
My_entry = Entry(frame, textvariable=string_var, width=40, state=DISABLED)
My_entry.place(relx=0.5, y=180, anchor=CENTER)
string_var2 = StringVar(value="TEXT ***")
My_entry2 = Entry(frame, textvariable=string_var2, width=40, show="*")
My_entry2.place(relx=0.5, y=220, anchor=CENTER)
string_var3 = StringVar(value="TEXT Normal")
My_entry3 = Entry(frame, textvariable=string_var3, width=40)
My_entry3.place(relx=0.5, y=260, anchor=CENTER)

root.mainloop()