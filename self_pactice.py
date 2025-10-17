from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
import fpdf
root =Tk()
file=askopenfilename(defaultextension=".txt", filetypes=[("all files", "*.*"),("Text ducuments", "*.txt")])
F=fpdf.FPDF
F.add_page(orientation="")
F.set_font("Arial", size=12)
with open(file, "r") as f:
    for line in f:
        F.write(5, line)
pdf= file.replace(".txt", ".pdf")
pdf.output(file)
root.mainloop()