from tkinter import *
def p(a):
    print(a)

def hello():
    a=3
    print("Hello Sparsh",p(a))
def h2():
    a=4
    print("Master welcome to my system",p(a))
root =Tk()
root.geometry("500x400")
f1 =Frame(root, borderwidth=6 , bg="green", relief=SUNKEN)
f1.pack()
b1= Button(f1, fg="violet", text="print now", command=hello)
b1.pack()
b2= Button(f1, fg="violet", text="print now", command=h2)
b2.pack()
root.mainloop()