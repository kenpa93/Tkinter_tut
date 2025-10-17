from tkinter import *
from tkinter import filedialog 
 
root = Tk()
root.geometry("300x230")
 
path = filedialog.askdirectory(initialdir="/", title="Select file")
print(path)                
b=Button(text="quit", command=root.destroy)
b.pack()
root.mainloop()