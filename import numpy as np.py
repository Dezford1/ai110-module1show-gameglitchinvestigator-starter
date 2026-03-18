import numpy as np
import matplotlib.pyplot as plt

# Define the function, tangent, and normal lines
def f(x):
    return 3*x**2 - 7

def tangent_line(x):
    return 6*x - 10

def normal_line(x):
    return -1/6 * x - 23/6

# Generate x values
x = np.linspace(-2, 3, 400)
y_f = f(x)
y_tangent = tangent_line(x)
y_normal = normal_line(x)

# Point at x = 1
x0 = 1
y0 = f(x0)

# Plot the function, tangent, and normal lines
plt.figure(figsize=(8, 6))
plt.plot(x, y_f, label=r'$f(x) = 3x^2 - 7$', color='blue')
plt.plot(x, y_tangent, label='Tangent Line: $y = 6x - 10$', color='red', linestyle='--')
plt.plot(x, y_normal, label='Normal Line: $y = -\\frac{1}{6}x - \\frac{23}{6}$', color='green', linestyle='--')

# Mark the point where the tangent and normal meet the function
plt.scatter([x0], [y0], color='black', zorder=5)
plt.text(x0 + 0.1, y0 - 2, f'({x0}, {y0})', fontsize=12)

# Labels and title
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.grid(True)
plt.xlim(-2, 3)
plt.ylim(-10, 20)
plt.legend()

plt.title("Graph of $f(x) = 3x^2 - 7$, Tangent Line, and Normal Line at $x = 1$")
plt.xlabel('x')
plt.ylabel('y')

plt.show()
