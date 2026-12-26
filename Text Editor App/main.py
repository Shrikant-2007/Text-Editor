# import tkinter for creating GUI App

import tkinter as tk
from tkinter import filedialog, messagebox

root=tk.Tk()
root.title("Swami Text Editor")
root.geometry("800x600")

text= tk.Text(
    root, 
    wrap=tk.WORD,
    font=("Helvetica",18)

)

text.pack(expand=True,fill=tk.BOTH)

# Main Logic

# f1:- to create a nnew file
def new_file():
    text.delete(1.0, tk.END)


# F2:- Open a new file
def open_file():
    file_path =  filedialog.askopenfilename( 
        defaultextension=".txt",
        filetypes=[("TextFiles", "*.txt")]


    )

    if file_path:
        # Open Selected File
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

# F3:- Save a file

def save_file():
    file_path=filedialog.asksaveasfilename(
        defaultextension= ".text",
        filetypes=[("Text Files", "*.txt")]


    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))

    messagebox.showinfo("Info", "File Saved Successfully")

# Menubar

menu=tk.Menu(root)
root.config(menu=menu)

file_menu= tk.Menu(menu)

#New, Open, Save, Exit
# Add File Menu to Menu Bar
menu.add_cascade(label="File", menu=file_menu)


file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)



# Start and keep the window open
root.mainloop()












