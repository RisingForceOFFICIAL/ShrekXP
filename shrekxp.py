import tkinter as tk
from tkinter import PhotoImage
import os
import sys

def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def main():
    root = tk.Tk()
    root.title("Windows XP")
    root.attributes('-fullscreen', True)
    root.configure(bg='black')
    
    # Load image
    img_path = resource_path("shrek.png")
    img = PhotoImage(file=img_path)
    
    # Create label with image
    label = tk.Label(root, image=img, bg='black')
    label.pack(expand=True)
    
    # Press any key or click to close
    root.bind('<Key>', lambda e: root.destroy())
    root.bind('<Button-1>', lambda e: root.destroy())
    root.bind('<Escape>', lambda e: root.destroy())
    
    root.mainloop()

if __name__ == "__main__":
    main()
