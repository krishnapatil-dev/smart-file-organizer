import tkinter as tk
from tkinter import filedialog
from organizer import organize_folder
from watcher import watch_folder
import threading

selected_path = ""

def choose_folder():
    global selected_path
    selected_path = filedialog.askdirectory()

    label.config(text=f"Selected: {selected_path}")

def run_once():
    if selected_path:
        organize_folder(selected_path)

def run_auto():
    if selected_path:
        threading.Thread(
            target= watch_folder,
            args= (selected_path,),
            daemon= True
        ).start()

root = tk.Tk()
root.title("Smart File Organizer")
root.geometry('400x200')

label = tk.Label(root, text= "No folder selected")
label.pack(pady=10)

btn_select = tk.Button(root, text="Select folder", command=choose_folder)
btn_select.pack(pady=10)

btn_run = tk.Button(root, text="Organize once", command=run_once)
btn_run.pack(pady=5)

btn_auto = tk.Button(root, text="Start Auto mode", command=run_auto)
btn_auto.pack(pady=5)


root.mainloop()