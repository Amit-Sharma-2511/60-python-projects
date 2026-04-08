import tkinter as tk

def say_hello():
    label.config(text="Hello, World!")

root = tk.Tk()
root.title("Hello World GUI")
root.geometry("300x200")

button = tk.Button(root, text="Click Me", command=say_hello)
button.pack(expand=True)

label = tk.Label(root, text="")
label.pack(expand=True)

root.mainloop()
