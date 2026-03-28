import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Listbox Selection")
root.geometry("350x300")

# -------- FRAME --------
frame = tk.Frame(root)
frame.pack(pady=20)

# -------- SCROLLBAR --------
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

# -------- LISTBOX --------
listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, height=10)
listbox.pack(side="left")

scrollbar.config(command=listbox.yview)

# -------- ADD ITEMS --------
for i in range(1, 31):
    listbox.insert(tk.END, f"Item {i}")

# -------- FUNCTION --------
def show_selected():
    try:
        selected = listbox.get(listbox.curselection())
        result_label.config(text="Selected: " + selected)
    except:
        messagebox.showwarning("Warning", "Please select an item")

# -------- BUTTON --------
btn = tk.Button(root, text="Show Selected", command=show_selected, bg="lightblue")
btn.pack(pady=10)

# -------- OUTPUT LABEL --------
result_label = tk.Label(root, text="", bg="lightgreen", width=25)
result_label.pack(pady=10)

root.mainloop()