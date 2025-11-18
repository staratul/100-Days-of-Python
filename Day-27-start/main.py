from tkinter import *

def button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label["text"] = new_text

window = Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)

my_label = Label(text="I am a label", font=("Arial", 24, "bold"))
my_label.grid(column=0, row=0)

my_label["text"] = "New Text"
my_label.config(text="Test Test")

button = Button(text="Click Me", command=button_clicked)
button.grid(column=1, row=1)

input = Entry()
input.grid(column=2, row=2)








window.mainloop()