""""
Filename: calculator.py
Author: Victoria Oliva
Created: 17-8-2025
Description: Attempt of graphical calculator using tkinter to make
this calculator visually pleasant. Python has been used to have multiple
choices on this calculator

"""
# Library imports
import tkinter as tk
from tkinter import messagebox

# I created multiple functions which the user has 4 options to choose

#choice a
def calculate_power(base, exponent):
    return base ** exponent

#choice b
def calculate_multiples(number, divisor):
    if divisor == 0:
        messagebox.showerror("Error", "Cannot divide by zero!")
        return None
    return number // divisor

#choice c
def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"

def create_power_tab(parent):
    frame = tk.Frame(parent)
    
    tk.Label(frame, text="Base:").pack()
    base_entry = tk.Entry(frame)
    base_entry.pack()
    
    tk.Label(frame, text="Exponent:").pack()
    exponent_entry = tk.Entry(frame)
    exponent_entry.pack()
    #On this argument, it's to create the formulas for the selected 
    #mathematical operation and it will trigger if they don't enter a valid number
    def calculate():
        try:
            base = float(base_entry.get())
            exponent = float(exponent_entry.get())
            result = calculate_power(base, exponent)
            result_label.config(text=f"Result: {result}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
    
    tk.Button(frame, text="Calculate", command=calculate).pack(pady=10)
    return frame

def create_multiples_tab(parent):
    frame = tk.Frame(parent)
    
    tk.Label(frame, text="Number:").pack()
    number_entry = tk.Entry(frame)
    number_entry.pack()
    
    tk.Label(frame, text="Divisor:").pack()
    divisor_entry = tk.Entry(frame)
    divisor_entry.pack()
    #On this argument, it's to create the formulas for the selected 
    #mathematical operation and it will trigger if they don't enter a valid number
    def calculate():
        try:
            number = int(number_entry.get())
            divisor = int(divisor_entry.get())
            result = calculate_multiples(number, divisor)
            if result is not None:
                result_label.config(text=f"Result: {result}")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers!")
    
    tk.Button(frame, text="Calculate", command=calculate).pack(pady=10)
    return frame

def create_even_odd_tab(parent):
    frame = tk.Frame(parent)
    
    tk.Label(frame, text="Number:").pack()
    number_entry = tk.Entry(frame)
    number_entry.pack()
    
    def check():
        try:
            number = int(number_entry.get())
            result = even_or_odd(number)
            result_label.config(text=f"The number is {result}")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer!")
    
    tk.Button(frame, text="Check", command=check).pack(pady=10)
    return frame

root = tk.Tk()
root.title("Virtual Calculator")
root.geometry("400x400")

notebook = tk.Frame(root)
notebook.pack(fill='both', expand=True, padx=10, pady=10)

power_frame = create_power_tab(notebook)
multiples_frame = create_multiples_tab(notebook)
even_odd_frame = create_even_odd_tab(notebook)

power_frame.grid(row=0, column=0, sticky="nsew")
multiples_frame.grid(row=0, column=0, sticky="nsew")
even_odd_frame.grid(row=0, column=0, sticky="nsew")

def show_frame(frame):
    frame.tkraise()

tk.Button(notebook, text="Calculate Power", command=lambda: show_frame(power_frame)).grid(row=1, column=0, pady=5)
tk.Button(notebook, text="Calculate Multiples", command=lambda: show_frame(multiples_frame)).grid(row=2, column=0, pady=5)
tk.Button(notebook, text="Even or Odd", command=lambda: show_frame(even_odd_frame)).grid(row=3, column=0, pady=5)

result_label = tk.Label(root, text="Result: ", font=("Arial", 14))
result_label.pack(pady=20)

show_frame(power_frame)

root.mainloop()