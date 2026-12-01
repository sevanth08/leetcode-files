import math
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


# 1. Maclaurin Series Calculation using only the 'math' module
def maclaurin_exp_sin(x, max_degree):
  approx = 0.0
  for n in range(1, max_degree + 1):
    # Formula: ((sqrt(2)^n) * sin(n * pi / 4) / n!) * x^n
    numerator = (math.sqrt(2) ** n) * math.sin(n * math.pi / 4) * (x**n)
    denominator = math.factorial(n)
    approx += numerator / denominator
  return approx


# 2. Graph Update Function for the GUI Slider
def update_plot(degree):
  degree = int(degree)
  ax.clear()

  # Generate x values from -3 to 3
  x_vals = [i * 0.05 for i in range(-60, 61)]
  y_actual = [math.exp(x) * math.sin(x) for x in x_vals]
  y_approx = [maclaurin_exp_sin(x, degree) for x in x_vals]

  # Plot actual function vs approximation
  ax.plot(
      x_vals, y_actual, label="Actual: $e^x \\sin(x)$", color="black", linewidth=2
  )
  ax.plot(
      x_vals,
      y_approx,
      "--",
      label=f"Maclaurin (Degree {degree})",
      color="crimson",
      linewidth=2,
  )

  # Formatting the axes
  ax.set_ylim(-5, 10)
  ax.set_xlim(-3, 3)
  ax.axhline(0, color="gray", linewidth=0.8)
  ax.axvline(0, color="gray", linewidth=0.8)
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.set_title("Maclaurin Series Approximation of $e^x \\sin(x)$")
  ax.set_xlabel("x")
  ax.set_ylabel("f(x)")
  ax.legend(loc="upper left")

  canvas.draw()


# 3. Tkinter GUI Setup
root = tk.Tk()
root.title("Maclaurin Series: e^x * sin(x)")

fig, ax = plt.subplots(figsize=(7, 4.5))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True)

slider = tk.Scale(
    root,
    from_=1,
    to=15,
    orient="horizontal",
    label="Polynomial Degree (n)",
    command=update_plot,
)
slider.set(3)  # Start at degree 3
slider.pack(fill="x", padx=20, pady=10)

# Initial render
update_plot(3)
root.mainloop()
