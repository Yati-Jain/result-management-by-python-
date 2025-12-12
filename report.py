from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
import sqlite3
class reportClass:
    def __init__(self,root):
        self.root = root
        self.root.title("student result management system")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg = "white")
        self.root.focus_force()
        #veriable
        self.var_course=StringVar()
        self.var_duration=StringVar()
        self.var_charges=StringVar()
        #title
        title = Label(self.root, text="view student result",padx=10, font=("Goudy Old Style", 20, "bold"), bg="orange", fg="#262626").place(x=10,y=15,width=1180,height=50)

        self.ver_search = StringVar()
        self.var_id = ""
        lbl_select = Label(self.root,text="Search by roll number ",font=("Goudy Old Style", 20, "bold"),bg="white").place(x=300,y=100)
        txt_select = Entry(self.root,textvariable=self.ver_search,font=("Goudy Old Style", 20),bg="lightyellow").place(x=560,y=100,width=150)


        btn_search = Button(self.root, text="search", font=("Goudy Old Style", 20, "bold"), bg="#2196f3", fg="white", cursor="hand2",command=self.search)
        btn_search.place(x=720, y=100, width=90, height=34)

        btn_clear = Button(self.root, text="Clear", font=("Goudy Old Style", 20, "bold"), bg="gray", fg="white", cursor="hand2",command=self.clear)
        btn_clear.place(x=820, y=100, width=90, height=34)





        lbl_roll = Label(self.root,text="Roll no. ",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=150,y=230, width=150,height=50)
        lbl_name = Label(self.root,text="Name ",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=300,y=230, width=150,height=50)
        lbl_course = Label(self.root,text="Course ",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=450,y=230, width=150,height=50)
        lbl_marks = Label(self.root,text="Marks Obtain ",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=600,y=230, width=150,height=50)
        lbl_full = Label(self.root,text="Full Marks",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=750,y=230, width=150,height=50)
        lbl_per = Label(self.root,text="Percentage",font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE).place(x=900,y=230, width=150,height=50)





        self.roll = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.roll.place(x=150,y=280, width=150,height=50)
        self.name = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.name.place(x=300,y=280, width=150,height=50)
        self.course = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.course.place(x=450,y=280, width=150,height=50)
        self.marks = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.marks.place(x=600,y=280, width=150,height=50)
        self.full = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.full.place(x=750,y=280, width=150,height=50)
        self.per = Label(self.root,font=("Goudy Old Style", 15, "bold"),bg="white",bd=2,relief=GROOVE)
        self.per.place(x=900,y=280, width=150,height=50)   



        btn_delete = Button(self.root, text="Delete", font=("Goudy Old Style", 20, "bold"), bg="red", fg="white", cursor="hand2",command=self.delete)
        btn_delete.place(x=500, y=350, width=150, height=34)







    def search(self):
        con = sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
             if self.ver_search.get()=="" :
                messagebox.showerror("Error","Roll no. should be required",parent = self.root)
             else:   
             
                cur.execute("select * from result where roll =? ",(self.ver_search.get(),))
                row=cur.fetchone()   
                if row!=None:
                    self.var_id=row[0]
                    self.roll.config(text=row[1]) 
                    self.name.config(text=row[2])
                    self.course.config(text=row[3])
                    self.marks.config(text=row[4])
                    self.full.config(text=row[5])
                    self.per.config(text=row[6])
                   
                else:
                  messagebox.showerror("Error","No record found",parent = self.root)                     
        except Exception as ex:
             messagebox.showerror("Error",f"Error due to{str(ex)}")




    def delete(self):
        con = sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            if self.var_id=="":
                messagebox.showerror("Error","search student result first",parent=self.root)
            else:
                cur.execute("select * from result where rid = ? ",(self.var_id,))
                row=cur.fetchone()
                if row ==None:
                        messagebox.showerror("Error","Invalid student result",parent=self.root)
                else:
                       op=messagebox.askyesno("confirm","Do you want to delete?",parent = self.root)  
                       if op == True:
                            cur.execute("delete from result where rid= ?",(self.var_id,))
                           
                            con.commit()
                            messagebox.showinfo("Delete", "result deleted Successfully",parent = self.root)
                            self.clear()

                   
        except Exception as ex:
             messagebox.showerror("Error",f"Error due to{str(ex)}")            






    def clear(self):
        self.var_id=""
        self.roll.config(text ="") 
        self.name.config(text ="")
        self.course.config(text ="")
        self.marks.config(text ="")
        self.full.config(text="")
        self.per.config(text="")
        self.ver_search.set("")



if __name__ == "__main__":

        root=Tk()
        obj=reportClass(root)
        root.mainloop()
