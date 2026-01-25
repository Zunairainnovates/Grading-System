import tkinter as tk
from tkinter import messagebox

def calculate_grade():
    try:
        marks = float(entry.get())
        if marks >= 90:
            grade = 'A+'
        elif marks >= 80:
            grade = 'A'
        elif marks >= 70:
            grade = 'B'
        elif marks >= 60:
            grade = 'C'
        else:
            grade = 'F'
        result_label.config(text=f'Grade: {grade}')
    except ValueError:
        messagebox.showerror('Invalid Input', 'Please enter a valid number')

root = tk.Tk()
root.title('Grading System')

tk.Label(root, text='Enter Marks:').pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text='Calculate Grade', command=calculate_grade).pack()
result_label = tk.Label(root, text='')
result_label.pack()

root.mainloop()