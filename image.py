from tkinter import *
root =Tk()
root.geometry("655x333")
photo = PhotoImage(file="ground.png")
imp =Label(image=photo)
imp.pack()
root.mainloop()