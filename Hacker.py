from tkinter import *
from tkinter import ttk
root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()
ttk.Label(frm, text="To hack email please click below button!").grid(column=2, row=2)
ttk.Button(frm, text="Hack", command=root.destroy).grid(column=3, row=3)
root.mainloop()