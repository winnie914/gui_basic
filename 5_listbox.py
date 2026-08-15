from tkinter import *

root = Tk()
root.title("GUI NAME")
root.geometry("640x480")

listbox = Listbox(root, selectmode="extended", height=0) #height=0이면 리스트에 있는값 다보임
listbox.insert(0,"apple")
listbox.insert(1,"strawberry")
listbox.insert(2,"banana")
listbox.insert(END,"watermelon")
listbox.insert(END,"grape")
listbox.pack()


def btncmd():
    #삭제
    #listbox.delete(0)
    
    #개수 확인
    #print("리스트에는",listbox.size(),"개가 있어요")
    
    #항목확인
    #print("1번째부터 3번째까지의 항목:",listbox.get(0,2))
    
    #선택된 항목 확인 (인덱스를 반환)
    print("선택된 항목:",listbox.curselection())
    
btn = Button(root, text="클릭", command=btncmd)
btn.pack()

root.mainloop()