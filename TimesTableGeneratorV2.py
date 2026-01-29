from tkinter import *
from tkinter.ttk import Combobox
window = Tk()
window.geometry("600x600")
window.title("Times Table Generator")
Number = IntVar()
Functions = StringVar()

def calculation():
    table = ""
    Number.get()
    Functions.get()
    if Functions.get() == "x":
        for i in range(1, 16):
            table = table + str(Number.get()) + "x" + str(i) + "=" + str((Number.get() * i)) + "\n"
        Multiplications.configure(text = table)
    elif Functions.get() == "/":
        for i in range(1, 16):
            table = table + str(Number.get()) + "/" + str(i) + "=" + str((Number.get() / i)) + "\n"
        Multiplications.configure(text = table)
    elif Functions.get() == "+":
        for i in range(1, 16):
            table = table + str(Number.get()) + "+" + str(i) + "=" + str((Number.get() + i)) + "\n"
        Multiplications.configure(text = table)
    elif Functions.get() == "-":
        for i in range(1, 16):
            table = table + str(Number.get()) + "-" + str(i) + "=" + str((Number.get() - i)) + "\n"
        Multiplications.configure(text = table)

Title = Label(window, text = "Times Table Generator ", font = ("Ariel", 30))
Numberbox = Label(window, text = "Choose a number: ", font = ("Ariel", 15))
Multiplications = Label(window)

Dropdown = Combobox(window, textvariable = Number)
Dropdown["values"] = list(range(1, 16))
choices = Combobox(window, textvariable = Functions)
choices["values"] = ["x", "/", "+", "-"]

SubmitButton = Button(window, text = "submit", bg = "purple", fg = "white", command = calculation)

Title.place(x = 100, y = 80)
Numberbox.place(x = 60, y = 140)
Multiplications.place(x = 100, y = 180)
Dropdown.place(x = 260, y = 146)
choices.place(x = 260, y = 176)
SubmitButton.place(x = 420, y = 144)

window.mainloop()