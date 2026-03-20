import tkinter as tk
from tkinter import messagebox

def on_click(button_text):
    current_text = entry.get()
    if button_text == "=":
        try:
            # Menghitung hasil dari string yang ada di input
            result = eval(current_text)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except Exception:
            messagebox.showerror("Error", "Input tidak valid")
            entry.delete(0, tk.END)
    elif button_text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, button_text)

# Inisialisasi Window Utama
root = tk.Tk()
root.title("Kalkulator Simpel")
root.geometry("300x400")
root.resizable(False, False)
root.configure(bg="#f0f0f0")

# Input Field (Layar)
entry = tk.Entry(root, font=("Helvetica", 24), borderwidth=0, relief="flat", justify="right")
entry.pack(fill="both", padx=20, pady=30)

# Frame untuk Tombol
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack()

# Daftar Tombol
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

row_val = 0
col_val = 0

for btn in buttons:
    # Styling tombol agar minimalis
    action = lambda x=btn: on_click(x)
    tk.Button(button_frame, text=btn, width=5, height=2, font=("Helvetica", 14),
              command=action, bg="white", relief="flat", 
              activebackground="#e0e0e0").grid(row=row_val, column=col_val, padx=5, pady=5)
    
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()