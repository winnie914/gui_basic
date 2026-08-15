import tkinter.messagebox as msgbox
from tkinter import *

root = Tk()
root.title("GUI NAME")
root.geometry("640x480")

frame = Frame(root)
frame.pack()

scrollbar = Scrollbar(frame)
scrollbar.pack(side="right",fill="y")

listbox = Listbox(frame, selectmode="extended", height=10,yscrollcommand=scrollbar.set)
for i in range(1,32):
    listbox.insert(END, str(i)+"일")
listbox.pack(side="left")

scrollbar.config(command=listbox.yview)
#listbox랑 scrollbar를 매핑, 각각 서로를 가리키도록

root.mainloop()