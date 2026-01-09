from tkinter import *
from tkinter import ttk
from googletrans import Translator,LANGUAGES

def change(text="type",source="English",destination="Hindi"):
    text1=text
    source1=source
    destination1=destination
    trans=Translator()
    trans1=trans.translate(text,src=source1,dest=destination1)
    # return trans1
    return trans1.text

def data():
    src=combo1_source.get()
    dest =combo1_destination.get()
    messg=source_txt.get(1.0,END)
    text_get =change(text=messg,source=src,destination=dest)
    des_txt.delete(1.0,END)
    des_txt.insert(END,text_get)




root = Tk()

root.title("Translator")
root.geometry("500x700")
root.config(bg="grey")
label_txt=Label(root,text="translator",font=("Time New Roman",40,"bold"))
label_txt.place(x=100,y=40,height=50,width=300)

frame=Frame(root).pack(side=BOTTOM)
label_txt=Label(root,text="Source text",font=("Time New Roman",20,"bold"),fg="Black",bg="gray")
label_txt.place(x=100,y=100,height=20,width=300)

source_txt=Text(frame,font=("Time New Roman",20,"bold"),wrap=WORD)
source_txt.place(x=10,y=130,height=150,width=480)

list_text= list(LANGUAGES.values())
combo1_source=ttk.Combobox(frame,value=list_text)
combo1_source.place(x=10,y=300,height=40,width=150)
combo1_source.set("English")


button_change=Button(frame,text="translate",relief=RAISED,command=data)
button_change.place(x=170,y=300,height=40,width=150)

combo1_destination=ttk.Combobox(frame,value=list_text)
combo1_destination.place(x=330,y=300,height=40,width=150)
combo1_destination.set("English")


label_txt=Label(root,text="Destination text",font=("Time New Roman",20,"bold"),fg="Black",bg="gray")
label_txt.place(x=100,y=360,height=20,width=300)


des_txt=Text(frame,font=("Time New Roman",20,"bold"),wrap=WORD)
des_txt.place(x=10,y=400,height=150,width=480)






root.mainloop()
