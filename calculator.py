import tkinter as tk
from tkinter import messagebox

def calculate_power(base, exponent):
    return base ** exponent

def calculate_multiples(number, divisor):
    if divisor == 0:
        messagebox.showerror("Error", "Cannot divide by zero!")
        return None
    return number // divisor

def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"

def on_calculate_power():
    try:
        base = float(base_entry.get())
        exponent = float(exponent_entry.get())
        result = calculate_power(base, exponent)
        result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

def on_calculate_multiples():
    try:
        number = int(multiples_number_entry.get())
        divisor = int(divisor_entry.get())
        result = calculate_multiples(number, divisor)
        if result is not None:
            result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid integers!")

def on_even_or_odd():
    try:
        number = int(even_odd_entry.get())
        result = even_or_odd(number)
        result_label.config(text=f"The number is {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer!")

root = tk.Tk()
root.title("Virtual Calculator")
root.geometry("400x300")

tab_control = tk.ttk.Notebook(root)

power_frame = tk.Frame(tab_control)
multiples_frame = tk.Frame(tab_control)
even_odd_frame = tk.Frame(tab_control)

tab_control.add(power_frame, text='Calculate Power')
tab_control.add(multiples_frame, text='Calculate Multiples')
tab_control.add(even_odd_frame, text='Even or Odd')

tk.Label(power_frame, text="Base:").pack()
base_entry = tk.Entry(power_frame)
base_entry.pack()

tk.Label(power_frame, text="Exponent:").pack()
exponent_entry = tk.Entry(power_frame)
exponent_entry.pack()

tk.Button(power_frame, text="Calculate", command=on_calculate_power).pack(pady=10)

tk.Label(multiples_frame, text="Number:").pack()
multiples_number_entry = tk.Entry(multiples_frame)
multiples_number_entry.pack()

tk.Label(multiples_frame, text="Divisor:").pack()
divisor_entry = tk.Entry(multiples_frame)
divisor_entry.pack()

tk.Button(multiples_frame, text="Calculate", command=on_calculate_multiples).pack(pady=10)

tk.Label(even_odd_frame, text="Number:").pack()
even_odd_entry = tk.Entry(even_odd_frame)
even_odd_entry.pack()

tk.Button(even_odd_frame, text="Check", command=on_even_or_odd).pack(pady=10)

result_label = tk.Label(root, text="Result: ")
result_label.pack(pady=20)

tab_control.pack(expand=1, fill='both')

root.mainloop()