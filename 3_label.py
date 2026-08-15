from tkinter import *

root = Tk()
root.title("GUI NAME")
root.geometry("640x480")

label1 = Label(root, text="안녕하세요")
label1.pack()

photo = PhotoImage(file = "gui_basic/image.png")
label2 = Label(root, image=photo)
label2.pack()

def change():
    label1.config(text="또 만나요")
    
    global photo2 #사진 바꾸려면 전역변수 처리 필수
    photo2= PhotoImage(file="gui_basic/image2.png")
    label2.config(image=photo2)
    
btn = Button(root, text="click", command=change)
btn.pack()

root.mainloop()