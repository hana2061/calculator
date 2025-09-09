import tkinter as tk
from PIL import Image , ImageTk, ImageFilter

#button functions

def buttons(value):
    current = entry.get()
    if value=="=":
        result=eval(str(entry.get()))
        entry.delete(0,tk.END)
        entry.insert(0,result)
    elif value=="AC":
        entry.delete(0,tk.END)
    elif value=="C":
        entry.delete(0,tk.END)
        entry.insert(0,current[:-1])
    elif value in ["1","2","3","4","5","6","7","8","9","0","."]:
        entry.insert(0,value)

    elif value in ["-" ,"/","*","+"]:
        entry.insert(0,value)
    
    


        


root=tk.Tk()
root.title("calculator")
root.geometry("280x350")
root.configure(bg="black")


entry=tk.Entry(root,text="" ,width=20,fg="black", font=("ariel",18))
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20)



val=["AC","C","%","/",
        "7","8","9","*",
        "4","5","6","-",
        "1","2","3","+",
        "=","0","."," "]
row=1
col=0
for i in val:
    button=tk.Button(root,text=i,width = 5 ,height=2,bg="white",command=lambda i=i: buttons(i))
    button.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col >=4:
        col = 0
        row += 1
root.mainloop()