import tkinter as tk
#from PIL import Image, ImageTk
#import subprocess
import os


def create_data():
    #subprocess.run(['python.exe', 'training_data.py'],shell=True)
    os.system('python facedetectionclass.py')
    #print("Tkinter is easy to use!")
    
    
    
def send_email():
    #subprocess.run(['python.exe', 'test_model.py'] ,shell=True)
    os.system('python FaceRecognizerClass.py')
    
    #print("Tkinter is easy to use!")
def close_window():
    root.destroy()
    

root = tk.Tk()
root.configure(background='#00041f')
#root.geometry("550x350+350+40")
root.geometry("750x430")
root.title("Anti-Theft System")
#root.configure(background="white")
facedetection=tk.Label(root, text=" Welcome to Anti-Theft System",fg="#049632",bg='#00041f',
                    font=('Times New Roman', '15'))
facedetection.grid(row=0, column=4)
root.resizable(0, 0)
#frame = tk.Frame(root, width=100, height=100width=100, height=100)
                    
root.background_image = tk.PhotoImage(file = 'wallpaper.png')
root.background_label = tk.Label(image=root.background_image)
root.background_label.place(in_= root,x=0, y=28,relwidth=1, relheight=.95)    


send = tk.Button(root,
                   text="Open Camera",
                   fg="orange",
                   bg="yellow",
                   cursor="hand2",
                   command=send_email, height = 2, width = 16,font=('Times New Roman', '15')).grid(row=30, column=3,padx=10,pady=150)

new_user = tk.Button(root,
                   text="New User",
                   fg="white",
                   bg="skyblue2",
                   cursor="hand2",
                   command=create_data, height = 2, width = 16,font=('Times New Roman', '15')).grid(row=30, column=4, pady=150,padx=11)

QUIT = tk.Button(root, 
                   text="QUIT", 
                   fg="white",
                   bg="red2",
                   cursor="hand2",
                   command=close_window, height = 2, width = 16,font=('Times New Roman', '15')).grid(row=30,column=5,padx=12,pady=150)

tk.mainloop()
#import subprocess
#subprocess.call('python.exe detect_theft.py --shape-predictor shape_predictor_68_face_landmarks.dat  --alarm alarm.wav',shell=True)
