import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
# Dataset
data = [(-1,0), (0,2), (1,4), (2,5), (4,7), (11,13), (12,16), (3,5.5), (20,25),(50,100)]
df = pd.DataFrame(data, columns=['x','y'])
x = df['x']
y = df['y']
# Regression calculations
slope, intercept = np.polyfit(x, y, 1)
correlation = df.corr().iloc[0,1]
# GUI Window
root = tk.Tk()
root.title("🌑 Dark Regression Tool 🌑")
root.geometry("1000x700")
root.configure(bg="#121212")
# Header
header = tk.Label(root, text="🌑 Least Squares Regression Tool 🌑", font=("Helvetica", 24, "bold"), bg="#121212", fg="#00ffcc")
header.pack(pady=15)
# Frame for plot and table
frame = tk.Frame(root, bg="#121212")
frame.pack(pady=10, fill='both')
# Scatter Plot + Regression line
fig, ax = plt.subplots(figsize=(6,5), dpi=100)
fig.patch.set_facecolor('#121212')
ax.set_facecolor('#1e1e1e')
ax.set_title("Scatter Plot with Regression Line", color='white')
ax.set_xlabel("x", color='white')
ax.set_ylabel("y", color='white')
ax.tick_params(axis='x', colors='white')
ax.tick_params(axis='y', colors='white')
ax.grid(True, linestyle='--', alpha=0.6, color='gray')
line, = ax.plot([], [], color='orange', linewidth=2, label='Regression Line')
canvas = FigureCanvasTkAgg(fig, master=frame)
canvas.get_tk_widget().pack(side='left', padx=10)
canvas.draw()
# Table showing data points
table_frame = tk.Frame(frame, bg="#121212")
table_frame.pack(side='right', padx=10)
table_label = tk.Label(table_frame, text="📋 Dataset", font=("Helvetica", 16, "bold"), bg="#121212", fg="#00ffcc")
table_label.pack(pady=5)
tree = ttk.Treeview(table_frame, columns=('x','y'), show='headings', height=10)
tree.heading('x', text='x')
tree.heading('y', text='y')
for xi, yi in data:
    tree.insert('', tk.END, values=(xi, yi))
tree.pack()
# Step-by-step solution
steps_label = tk.Label(root, text="Step-by-Step Solution:", font=("Helvetica", 16, "bold"), bg="#121212", fg="#00ffcc")
steps_label.pack(pady=5)
steps_text = tk.Text(root, height=6, font=("Helvetica", 14), bg="#1e1e1e", fg='white')
steps_text.insert(tk.END, f"1 - Compute Slope (m) = {slope:.4f}\n")
steps_text.insert(tk.END, f"2 - Compute Intercept (b) = {intercept:.4f}\n")
steps_text.insert(tk.END, f"3 - Correlation Coefficient (r) = {correlation:.4f}\n")
steps_text.insert(tk.END, "4 - Predict y for given x using y = m*x + b")
steps_text.config(state='disabled')
steps_text.pack(pady=5, padx=20, fill='x')
# Function to draw Scatter Plot immediately on startup
def draw_initial_scatter():
    ax.clear()
    ax.set_facecolor('#1e1e1e')
    ax.set_title("Scatter Plot with Regression Line", color='white')
    ax.set_xlabel("x", color='white')
    ax.set_ylabel("y", color='white')
    ax.grid(True, linestyle='--', alpha=0.6, color='gray')
    ax.scatter(x, y, color='cyan', s=80, label='Data Points')
    ax.plot(x, slope*np.array(x)+intercept, color='orange', linewidth=2, label='Regression Line')
    ax.legend(facecolor='#1e1e1e', edgecolor='white', labelcolor='white')
    canvas.draw_idle()
# Draw scatter plot immediately
draw_initial_scatter()
# Animate solution
def animate_solution():
    ax.clear()
    ax.set_facecolor('#1e1e1e')
    ax.set_title("Scatter Plot with Regression Line", color='white')
    ax.set_xlabel("x", color='white')
    ax.set_ylabel("y", color='white')
    ax.grid(True, linestyle='--', alpha=0.6, color='gray')
    x_data, y_data = [], []
    def update(i):
        if i < len(x):
            ax.scatter(x[i], y[i], color='cyan', s=80)
        ax.plot(x, slope*np.array(x)+intercept, color='orange', linewidth=2)
        canvas.draw_idle()
    ani = FuncAnimation(fig, update, frames=len(x)+5, interval=600, repeat=False)
animate_btn = ttk.Button(root, text="Animate Solution", command=animate_solution)
animate_btn.pack(pady=10)
# Inputs and prediction
input_frame = tk.Frame(root, bg="#121212")
input_frame.pack(pady=15)
x_label = tk.Label(input_frame, text="Enter x value:", font=("Helvetica", 16), bg="#121212", fg='white')
x_label.grid(row=0, column=0, padx=5)
x_entry = tk.Entry(input_frame, font=("Helvetica", 16), width=10)
x_entry.grid(row=0, column=1, padx=5)
# Prediction function
def predict_value():
    try:
        x_val = float(x_entry.get())
        y_val = slope * x_val + intercept
        result_label.config(text=f"Predicted y = {y_val:.4f}")
        ax.scatter(x_val, y_val, color='red', s=100)
        canvas.draw_idle()
    except:
        messagebox.showerror("Input Error", "Please enter a valid number.")
predict_btn = ttk.Button(input_frame, text="Predict y", command=predict_value)
predict_btn.grid(row=0, column=2, padx=10)
# Result label
result_label = tk.Label(root, text="Predicted y =", font=("Helvetica", 18, "bold"), bg="#121212", fg="#ff6666")
result_label.pack(pady=10)
# Info box
info = tk.Label(root, text=f"Slope: {slope:.4f}    Intercept: {intercept:.4f}    Correlation: {correlation:.4f}", font=("Helvetica", 16), bg="#121212", fg="#00ffcc")
info.pack(pady=5)
root.mainloop()