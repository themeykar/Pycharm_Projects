from tkinter import *

# how to create a Button
def button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label.config(text=new_text)


window = Tk()
window.title("My first GUI program")
window.minsize(500, 300)
window.config(padx=20, pady=20)


# how to create a label
my_label = Label(text="I Am a Label", font=("Arial", 24, "italic"))
my_label.config(text="New Text")
my_label.grid(column=0, row=0)

# how we change or update properties of a particular component

button = Button(text="Click Me", command=button_clicked)
button.grid(column=1, row=1)

new_button = Button(text="New Button")
new_button.grid(column=2, row=0)

#Entry component
input = Entry(width=10)
input.grid(column=3, row=2)




window.mainloop()