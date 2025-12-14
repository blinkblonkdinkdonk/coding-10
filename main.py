from tkinter import *

window = Tk()
window.title("length converter")
window.geometry("100x100")

Label(window, text="enter inches to be transfered to centimeters: ").pack()

inches= Entry(window)
inches.pack()
centimeters = Label(window, text="")
centimeters.pack()
def convert():
    Inches= float(inches.get())
    cm=Inches*2.54
    centimeters.config(text=f"{cm} cm")

button = Button(window, text="convert", command=convert).pack()
window.mainloop()