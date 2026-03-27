from tkinter import *

# how to create a Button
def button_clicked():
    new_text = input.get()
    print("I got clicked")
    my_label.config(text=new_text)


window = Tk()
window.title("My first GUI program")
window.minsize(500, 300)


# how to create a label
my_label = Label(text="I Am a Label", font=("Arial", 24, "italic"))
my_label.pack()
# my_label.place(x=100, y=200)
# my_label.grid(column=0, row=0)

# how we change or update properties of a particular component
my_label["text"] = "New Text"
my_label.config(text="New Text")
my_label.pack()

# def display_message():
#     user_input = input.get()
#     my_label["text"] = f"{user_input}"


button = Button(text="Click Me", command=button_clicked)
button.pack()

#Entry component
input = Entry(width=10)
input.pack()






window.mainloop()