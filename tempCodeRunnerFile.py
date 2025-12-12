def delete(self):
        con = sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            if self.var_course.get()=="":
                messagebox.showerror("Error","Course name should be required",parent=self.root)
            else:
                cur.execute("select * from course where name = ? ",(self.var_course.get(),))
                row=cur.fetchone()
                if row ==None:
                        messagebox.showerror("Error","Please select a course from list",parent=self.root)
                else:
                       op=messagebox.askyesno("confirm","Do you want to delete?",parent = self.root)  
                       if op == True:
                            cur.execute("delete from course where name= ?",(self.var_course.get(),))
                           
                            con.commit()
                            messagebox.showinfo("Delete", "Course deleted Successfully",parent = self.root)
                            self.clear()

                   
        except Exception as ex:
             messagebox.showerror("Error",f"Error due to{str(ex)}")   