from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import *
root = Tk()
root.geometry("400x550")
root.config(bg="grey")


address_book = {}


def add():
    namevalue = entry1.get()
    addressvalue = entry2.get()
    mobilevalue = entry3.get()
    emailvalue = entry4.get()
    address_book[namevalue] = (addressvalue,mobilevalue,emailvalue)
    listbox1.insert(END,namevalue)
    clear_entries()
    messagebox.showinfo("Success!","Content has been added successfully")

def clear_entries():
    entry1.delete(0,END)
    entry2.delete(0,END)
    entry3.delete(0,END)
    entry4.delete(0,END) 

def edit():
    selected_name = listbox1.get(listbox1.curselection())
    contact_info = address_book[selected_name]
    entry1.delete(0,END)
    entry1.insert(0,selected_name)
    entry2.delete(0,END)
    entry2.insert(0,contact_info[0])
    entry3.delete(0,END)
    entry3.insert(0,contact_info[1])
    entry4.delete(0,END)
    entry4.insert(0,contact_info[2])

def delete():
    selected_row = listbox1.curselection()
    for i in selected_row[::-1]:
        listbox1.delete(i)

def open():
    file = askopenfile(title="open")
    listbox1.delete(0,END)
    items = file.readlines()
    for i in items:
        listbox1.insert(END,i)

def save():
    file2 = asksaveasfile(defaultextension=".txt")
    for i in listbox1.get(0,END):
        print(i,file=file2)
        listbox1.delete(0,END)


button1 = Button(root,text="Update/Add",command=add)
button1.place(x=280,y=160)
button2 = Button(root,text="Edit",font=(5),command=edit)
button2.place(x=60,y=460)
button3 = Button(root,text="Save",font=(5),command=save)
button3.place(x=160,y=460)
button4 = Button(root,text="Delete",font=(5),command=delete)
button4.place(x=260,y=460)
button5 = Button(root,text="Open",command=open)
button5.place(x=280,y=130)


label1 = Label(root,text="Address book app",font=("Ariel",22))
label1.place(x=90,y=15)
label2 = Label(root,text="Enter Name")
label2.place(x=20,y=70)
label3 = Label(root,text="Enter Address")
label3.place(x=20,y=100)
label4 = Label(root,text="Enter Mobile")
label4.place(x=20,y=130)
label5 = Label(root,text="Enter Email")
label5.place(x=20,y=160)


listbox1 = Listbox(root,width=60,height=15)
listbox1.place(x=20,y=200)

entry1 = Entry(root,width=10)
entry1.place(x=180,y=70)

entry2 = Entry(root,width=10)
entry2.place(x=180,y=100)

entry3 = Entry(root,width=10)
entry3.place(x=180,y=130)

entry4 = Entry(root,width=10)
entry4.place(x=180,y=160)









root.mainloop()





