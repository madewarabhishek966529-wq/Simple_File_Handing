import os
import tkinter as tk
from tkinter import messagebox

# ================= FUNCTIONS =================

def clear_fields():
    file_name_entry.delete(0, tk.END)
    text_box.delete("1.0", tk.END)


def create_file():
    name = file_name_entry.get().strip() + ".txt"
    text = text_box.get("1.0", tk.END).strip()

    try:
        with open(name, "w") as f:
            f.write(text)

        messagebox.showinfo("Success", "File created!")
        clear_fields()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def read_file():
    name = file_name_entry.get().strip() + ".txt"

    try:
        with open(name, "r") as f:
            content = f.read()

        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, content)

        # Clear only filename
        file_name_entry.delete(0, tk.END)

    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")


def add_text():
    name = file_name_entry.get().strip() + ".txt"
    text = text_box.get("1.0", tk.END).strip()

    try:
        with open(name, "a") as f:
            f.write("\n" + text)

        messagebox.showinfo("Success", "Text added!")
        clear_fields()

    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")


def delete_text():
    name = file_name_entry.get().strip() + ".txt"
    remove_text = text_box.get("1.0", tk.END).strip()

    try:
        with open(name, "r") as f:
            content = f.read()

        content = content.replace(remove_text, "")

        with open(name, "w") as f:
            f.write(content)

        messagebox.showinfo("Success", "Text removed!")
        clear_fields()

    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")


def delete_file():
    name = file_name_entry.get().strip() + ".txt"

    if os.path.exists(name):
        os.remove(name)

        messagebox.showinfo("Success", "File deleted!")
        clear_fields()

    else:
        messagebox.showerror("Error", "File not found!")


# ================= GUI =================

root = tk.Tk()
root.title("File Manager")
root.geometry("500x550")
root.config(bg="lightblue")

# Title
title = tk.Label(
    root,
    text="FILE MANAGER",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

# File Name
file_label = tk.Label(
    root,
    text="Enter File Name:",
    bg="lightblue",
    font=("Arial", 12)
)
file_label.pack()

file_name_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 12)
)
file_name_entry.pack(pady=5)

# Text Box
text_label = tk.Label(
    root,
    text="Enter Text:",
    bg="lightblue",
    font=("Arial", 12)
)
text_label.pack()

text_box = tk.Text(
    root,
    height=12,
    
    width=50,
    font=("Arial", 11)
)
text_box.pack(pady=10)

# Buttons
btn_create = tk.Button(
    root,
    text="Create File",
    width=20,
    command=create_file
)
btn_create.pack(pady=5)

btn_read = tk.Button(
    root,
    text="Read File",
    width=20,
    command=read_file
)
btn_read.pack(pady=5)

btn_add = tk.Button(
    root,
    text="Add Text",
    width=20,
    command=add_text
)
btn_add.pack(pady=5)

btn_delete_text = tk.Button(
    root,
    text="Delete Text",
    width=20,
    command=delete_text
)
btn_delete_text.pack(pady=5)

btn_delete_file = tk.Button(
    root,
    text="Delete File",
    width=20,
    command=delete_file
)
btn_delete_file.pack(pady=5)

btn_exit = tk.Button(
    root,
    text="Exit",
    width=20,
    command=root.quit
)
btn_exit.pack(pady=10)

# Run GUI
root.mainloop()