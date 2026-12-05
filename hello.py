import tkinter as tk

root = tk. Tk()
root.title("My first application")
root.geometry("800x500")

hello_label = tk.Label (
    root,
    text="Hello World",
    font=("Arial",20)
)
hello_label.pack(pady=50) 

def say_hello():
    hello_label.config(text="Welcome to Employee Management")

hello_button = tk.Button(
    root,
    text="Enter",
    command=say_hello
)
hello_button.pack()


root.mainloop()

