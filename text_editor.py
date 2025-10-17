from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os 
from fpdf import FPDF
def newfile():
    global file
    root.title("Untitled - Kaipad")
    fill = None
    textarea.delete(1.0, END)

def openfile():
    global file
    file = askopenfilename(defaultextension = ".txt", filetypes=[("All files","*.*"),("Text Documents", "*.txt")])
    if file =="":
        file=None
    
    else:
        root.title(os.path.basename(file)+"- Kaipad")
        textarea.delete(1.0,END)
        f=open(file,"r")
        textarea.insert(1.0,f.read())
        f.close()

def savefile():
    global file
    if file ==None:
        file=asksaveasfilename(initialfile='Untitled.txt', defaultextension=".txt", filetypes=[("All files", "*.*"),("Text document","*.txt")])
        if file=="":
            file=None
        else:


            f=open(file,"w")
            f.write(textarea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file)+"- Kaipad")
            print("File saved")
    else:
        f=open(file,"w")
        f.write(textarea.get(1.0,END))
        f.close()
        
def quitapp():
    root.destroy()


def copy():
    textarea.event_generate(("<<copy>>"))

def cut():
    textarea.event_generate(("<<cut>>"))

def paste():
    textarea.event_generate(("<<paste>>"))

def about():
    showinfo("Kaipad","Kaipad by Kai Blaze")

# def export():
#    pdf =FPDF
#    pdf.set_font("Lucida",'', size=24)
#    pdf.cell(200,10,f"{textarea.get(1.0,END)}",ln=True)
#    pdf.output("data.pdf")

root=Tk()
root.title("Kaipad")
root.geometry("577x466")
textarea=Text(root,font="lucida 24", background="black", foreground="light green",exportselection=True)
file=None
textarea.pack()
menubar=Menu(root)
filemenu=Menu(menubar,tearoff=0)
filemenu.add_command(label="New", command=newfile)
filemenu.add_command(label="open", command=openfile)
filemenu.add_command(label="save", command=savefile)
filemenu.add_separator()
filemenu.add_command(label="quit", command=quitapp)
menubar.add_cascade(label="File", menu=filemenu)
#__________________________________________________________________________________________________________________
editmenu=Menu(menubar,tearoff=0)
editmenu.add_command(label="Cut", command=cut)
editmenu.add_command(label="copy", command=copy)
editmenu.add_command(label="Paste",command=paste)
menubar.add_cascade(label="Edit", menu=editmenu)
#_________________________________________________________________________________________________________________
# ex=Menu(menubar,tearoff=0)
# ex.add_command(label="Export", command=export)
# menubar.add_cascade(label="Export", menu=ex)
#_________________________________________________________________________________________________________________
helpmenu=Menu(menubar,tearoff=0)
helpmenu.add_command(label="Help", command=about)
menubar.add_cascade(label="Help", menu=helpmenu)
#_________________________________________________________________________________________________________________
root.config(menu=menubar)
root.mainloop()