import tkinter as tk
from tkinter import messagebox
import math


def on_click(btn):
    current = entry.get()

    if btn == "=":
        calculate()
    elif btn == "C":
        entry.delete(0, tk.END)
    elif btn == "⌫":
        entry.delete(len(current) - 1, tk.END)

    # Square logic: Immediately squares the current display
    elif btn == "x²":
        try:
            val = float(current)
            result = val ** 2
            update_display(result, f"{val}²")
        except:
            messagebox.showerror("Error", "Invalid Input")

    # Percentage logic: Converts current number to decimal (e.g., 50 -> 0.5)
    elif btn == "%":
        try:
            val = float(current)
            result = val / 100
            update_display(result, f"{val}%")
        except:
            messagebox.showerror("Error", "Invalid Input")

    else:
        entry.insert(tk.END, btn)


def update_display(result, history_text):
    entry.delete(0, tk.END)
    entry.insert(tk.END, str(result))
    history_list.insert(tk.END, f"{history_text} = {result}")


def calculate():
    expression = entry.get()
    try:
        result = eval(expression)
        update_display(result, expression)
    except:
        messagebox.showerror("Error", "Invalid Expression")


def toggle_history():
    if history_frame.winfo_viewable():
        history_frame.grid_remove()
        toggle_btn.config(text="Show History")
    else:
        history_frame.grid(row=0, column=1, rowspan=2, sticky="ns", padx=5)
        toggle_btn.config(text="Hide History")


root = tk.Tk()
root.title("Modern Python Calc")
root.configure(bg='#2c3e50')

# --- DISPLAY ---
calc_container = tk.Frame(root, bg='#2c3e50')
calc_container.grid(row=0, column=0, padx=10, pady=10)

entry = tk.Entry(calc_container, width=18, font=('Arial', 20), justify='right', bd=0)
entry.grid(row=0, column=0, columnspan=4, pady=15, padx=5)

# --- BUTTON LAYOUT ---
buttons = [
    '(', ')', '%', '/',
    '7', '8', '9', '*',
    '4', '5', '6', '-',
    '1', '2', '3', '+',
    'C', '0', '.', '⌫',
    'x²'
]

r, c = 1, 0
for btn in buttons:
    color = '#34495e' if btn.isdigit() or btn == '.' else '#e67e22'
    if btn == 'C': color = '#c0392b'

    tk.Button(calc_container, text=btn, width=5, height=2, bg=color, fg='white',
              font=('Arial', 12, 'bold'), relief="flat",
              command=lambda x=btn: on_click(x)).grid(row=r, column=c, padx=2, pady=2)
    c += 1
    if c > 3: c = 0; r += 1

# Bottom row buttons
tk.Button(calc_container, text="=", width=8, bg='#27ae60', fg='white', font=('Arial', 12, 'bold'),
          command=calculate).grid(row=6, column=1, columnspan=2, pady=5)
toggle_btn = tk.Button(calc_container, text="History Menu", width=10, bg='#7f8c8d', fg='white',
                       command=toggle_history)
toggle_btn.grid(row=6, column=3, columnspan=2, pady=5)

# --- SCROLLABLE HISTORY ---
history_frame = tk.Frame(root, bg='#34495e')
v_scroll = tk.Scrollbar(history_frame, orient="vertical")
h_scroll = tk.Scrollbar(history_frame, orient="horizontal")

history_list = tk.Listbox(history_frame, width=25, height=14, bg='#ecf0f1',
                          yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

v_scroll.config(command=history_list.yview)
h_scroll.config(command=history_list.xview)

tk.Label(history_frame, text="History", bg='#34495e', fg='white').grid(row=0, column=0)
history_list.grid(row=1, column=0, sticky="nsew")
v_scroll.grid(row=1, column=1, sticky="ns")
h_scroll.grid(row=2, column=0, sticky="ew")

root.mainloop()
