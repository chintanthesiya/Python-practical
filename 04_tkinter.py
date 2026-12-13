# Tkinter: used to create simple desktop GUI applications

import tkinter as tk

def show_message():
    name = name_entry.get()
    result_label.config(text="Hello, " + name)

window = tk.Tk()
window.title("Simple Greeting App")
window.geometry("300x180")

tk.Label(window, text="Enter your name:").pack(pady=8)

name_entry = tk.Entry(window)
name_entry.pack()

tk.Button(window, text="Submit", command=show_message).pack(pady=10)

result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()
