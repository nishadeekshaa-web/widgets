from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox
root=Tk()
root.title('Image')
root.geometry('400x400')
def msg():
    messagebox.showwarning("Alert","Stop! Virus Found.")
button=Button(root,text="Scan for Virus",command=msg)
button.place(x=40,y=80)
upload=Image.open("pythonimg.jpg")
image=ImageTk.PhotoImage(upload)
label=Label(root,image=image,height=350,width=300)
label.place(x=50,y=0)
label2=Label(root,text="This is how you add image in Tkinter Window")
label2.place(x=40,y=360)
root.mainloop()