# -*- coding: utf-8 -*-


import tkinter as tk

 
file = 'tempfile.temp' 
class user:
    def Signup():
        global email
        global roots
        roots = tk.Tk()
        roots.title('Signup') 
        intruction = tk.Label(roots, text='Welcome to Anti-Theft System\n',fg="#049632",
        font=('Times New Roman', '15')) 
        intruction.grid(row=0, column=1) 
        roots.geometry("390x190")
        roots.title("Anti-Theft System")
        emailLabel = tk.Label(roots, text='Enter Your Email : ') 
        emailLabel.grid(row=3, column=0) 
        email = tk.Entry(roots)
        email.grid(row=3, column=1)
        email.place(x = 100,y= 50,height = 25,width = 230)
        send= tk.Button(roots, 
                   text="OK", 
                   fg="white",
                   bg="red2",
                   cursor="hand2",
                   command=insert_email, height = 1, width = 8,font=('Times New Roman', '15')).grid(row=13, column=1,padx=60,pady=20)
        roots.resizable(0, 0)
        tk.mainloop()
 
     
def insert_email():
     with open(file, 'w') as f:
          f.write(email.get()) 
          f.close() 
          roots.destroy()
          import FacedetectionGui
          FacedetectionGui