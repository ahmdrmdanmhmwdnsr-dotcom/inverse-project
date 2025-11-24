import tkinter as tk
from tkinter import messagebox

def determinant(matrix, steps):
    """Calculate the determinant with detailed explanation."""
    n = len(matrix)
    if n != len(matrix[0]):
        raise ValueError("Matrix A must be square for determinant calculation.")
    
    steps.append("Step 1: Calculate the determinant of the matrix A, which is |A|.")
    steps.append(f"  Matrix size: {n}x{n}")
    
    if n == 1:
        det = matrix[0][0]
        steps.append(f"  |A| = {det} (1x1 matrix)")
        return det
    if n == 2:
        det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        steps.append(f"  |A| = ({matrix[0][0]} * {matrix[1][1]}) - ({matrix[0][1]} * {matrix[1][0]}) = {det}")
        return det
    
    det = 0
    steps.append("  Using expansion by the first row:")
    for j in range(n):
        sub_matrix = [row[:j] + row[j+1:] for row in matrix[1:]]
        sign = (-1) ** j
        minor_det = determinant(sub_matrix, [])  # Recursive calculation without printing
        det += sign * matrix[0][j] * minor_det
        steps.append(f"    For element A[0][{j}] = {matrix[0][j]}, sign = {sign}, M_0{j} = {minor_det}, contribution = {sign * matrix[0][j] * minor_det}")
    steps.append(f"  Calculated |A| = {det}.")
    return det

def calculate_determinant_only(A, steps):
    """Calculate only the determinant of A."""
    steps.append("Calculating the determinant of matrix A.")
    det = determinant(A, steps)
    steps.append(f"\nFinal Determinant: |A| = {det}")
    return det

def create_entries():
    """Create entry fields for matrix A based on n."""
    try:
        n = int(entry_n.get())
        if n <= 0 or n > 10:  # Limit to avoid large grids
            raise ValueError("n must be between 1 and 10.")
        
        # Clear previous entries
        for widget in frame_A.winfo_children():
            widget.destroy()
        
        global entries_A
        entries_A = []
        
        tk.Label(frame_A, text="Matrix A:").grid(row=0, column=0, columnspan=n)
        for i in range(n):
            row_entries = []
            for j in range(n):
                entry = tk.Entry(frame_A, width=5)
                entry.grid(row=i+1, column=j)
                row_entries.append(entry)
            entries_A.append(row_entries)
        
        btn_det.pack()
        
    except ValueError as e:
        messagebox.showerror("Error", f"Invalid input: {str(e)}")

def run_determinant():
    """Run the determinant calculator from the interface."""
    try:
        A = []
        for row_entries in entries_A:
            row = [float(entry.get()) for entry in row_entries]
            A.append(row)
        
        steps = []
        det = calculate_determinant_only(A, steps)
        
        # Display steps in the text area
        text_output.delete(1.0, tk.END)
        text_output.insert(tk.END, "\n".join(steps))
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Create the graphical interface
root = tk.Tk()
root.title("Calculate Matrix Determinant")
root.geometry("800x600")

# Force the window to show
root.update()
root.deiconify()

print("Program is running... The window should appear now.")

tk.Label(root, text="Enter the matrix size n (n x n):").pack()
entry_n = tk.Entry(root)
entry_n.pack()

tk.Button(root, text="Create Entry Fields", command=create_entries).pack()

frame_A = tk.Frame(root)
frame_A.pack()

btn_det = tk.Button(root, text="Calculate Determinant", command=run_determinant)

text_output = tk.Text(root, height=25, width=80)
text_output.pack()

root.mainloop()
