from tkinter import *
def cl():
    i=1
    b.insert(ACTIVE, f"{i}")
root =Tk()
root.geometry("633x400")
root.title("Listbox")
b = Listbox(root)
b.pack()
a=Button(root, text="Apply",command=cl)
a.pack()
root.mainloop()