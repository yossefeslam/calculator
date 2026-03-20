from tkinter import *
root=Tk()
root.title("calculator")
root.geometry("300x400")
root.resizable(width=0, height=0)
root.configure(bg="black")
screen=Entry(root, border=10, width=30, font="Arial 21", bg="lightgray")
def click(number):
    screen.insert(index=32, string=number)
def add():
    screen.insert(index=32, string="+")
def clear():
    screen.delete(0, END)



def equal():
    current=screen.get()
    list=current.split("+")
    result=int(list[0])+int(list[1])
    clear()
    screen.insert(index=32, string=result)





# buttons
Button1=Button(root, text="7", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("7"))
Button1.place(x=10, y=60)
Button2=Button(root, text="8", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("8"))
Button2.place(x=80, y=60)
Button3=Button(root, text="9", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("9"))
Button3.place(x=150, y=60)
Button4=Button(root, text="4", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("4"))
Button4.place(x=10, y=130)
Button5=Button(root, text="5", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("5"))
Button5.place(x=80, y=130)
Button6=Button(root, text="6", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("6"))
Button6.place(x=150, y=130)
Button7=Button(root, text="1", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("1"))
Button7.place(x=10, y=200)
Button8=Button(root, text="2", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("2"))
Button8.place(x=80, y=200)
Button9=Button(root, text="3", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("3"))
Button9.place(x=150, y=200)
Button10=Button(root, text="0", font="Arial 19 bold", bg="gray", border=10,padx=10, pady=5, command=lambda: click("0"))
Button10.place(x=10, y=270)
Button11=Button(root, text="+", font="Arial 19 bold", bg="SkyBlue", border=15,height=4, width=3, command=add)
Button11.place(x=220, y=60)
Button12=Button(root, text="C", font="Arial 19 bold", bg="crimson", border=10,height=1, width=7, command=clear)
Button12.place(x=85, y=275)
Button13=Button(root, text="=", font="Arial 19 bold", bg="Khaki", border=15,height=4, width=3, command=equal)
Button13.place(x=220, y=220)
screen.pack()
root.mainloop()
