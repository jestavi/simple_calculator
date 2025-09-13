import tkinter as tk

# Function to handle button clicks
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(entry.get()))
            entry_var.set(result)
        except:
            entry_var.set("Error")
    elif text == "AC":
        entry_var.set("")
    else:
        entry_var.set(entry_var.get() + text)

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("360x520")
root.resizable(False, False)
root.configure(bg="black")

# Entry widget (display)
entry_var = tk.StringVar()
entry = tk.Entry(root, textvar=entry_var, font=("Arial", 32), bd=0, bg="black", fg="white", justify="right", insertbackground="white")
entry.pack(fill="both", ipadx=8, ipady=25, padx=10, pady=10)

# Button layout
buttons = [
    ['AC', '%', '/', '*'],
    ['7', '8', '9', '-'],
    ['4', '5', '6', '+'],
    ['1', '2', '3', '='],
    ['0', '.', '=', '=']
]

# Frame for buttons
frame = tk.Frame(root, bg="black")
frame.pack()

# Button creation
for i, row in enumerate(buttons):
    for j, button in enumerate(row):
        if button == "=":
            b = tk.Button(frame, text=button, font=("Arial", 24), bg="#FF9500", fg="white",
                          activebackground="#FFB347", activeforeground="white",
                          width=4, height=2, bd=0, relief="ridge")
        elif button in ['AC', '%', '/', '*', '-', '+']:
            b = tk.Button(frame, text=button, font=("Arial", 24), bg="#505050", fg="white",
                          activebackground="#686868", activeforeground="white",
                          width=4, height=2, bd=0, relief="ridge")
        else:
            b = tk.Button(frame, text=button, font=("Arial", 24), bg="#333333", fg="white",
                          activebackground="#444444", activeforeground="white",
                          width=4, height=2, bd=0, relief="ridge")
        b.grid(row=i, column=j, padx=5, pady=5)
        b.bind("<Button-1>", click)

root.mainloop()
