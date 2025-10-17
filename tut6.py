from tkinter import *
def cb():
    root.geometry(f"{a.get()}x{b.get()}")
root =Tk()
hvalue = IntVar()
pvalue = IntVar()
a = Entry(root , textvariable = hvalue)
b = Entry(root , textvariable = pvalue)
a.pack()
b.pack()
d =Button(text="Apply", command = cb)
d.pack()
root.mainloop()
