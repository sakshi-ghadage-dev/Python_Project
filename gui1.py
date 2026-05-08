#basic gui code

import tkinter as tk
box=tk.Tk()                 #object created for programming
box.title("GUI PROGRAM")
box.geometry("500x400")     #window size

#create table
label1=tk.Label(box,text="Welcome to GUI coding")
label1.pack(pady=20)

#buttons
btn=tk.Button(box,text="Click on this",command='on_button_click')
btn.pack(pady=30)

#gui window show
box.mainloop()
