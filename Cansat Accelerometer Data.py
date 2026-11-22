
import fitz  # PyMuPDF
import re
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import cumulative_trapezoid


# --------------------------------------------------
# 1. EXTRACT AND CLEAN DATA FROM PDF
# --------------------------------------------------

pdf_path = "accelerometer_data.pdf"

document = fitz.open(pdf_path)

# Extract all text from every page
pdf_text = ""

for page in document:
    pdf_text += page.get_text() + "\n"

document.close()

# Match the six values in each measurement.
# We only capture the FINAL three (converted m/s^2 values).

number = r"[-+]?\d+(?:\.\d+)?"

pattern = (
    rf"X:\s*{number}\s+"
    rf"Y:\s*{number}\s+"
    rf"Z:\s*{number}\s+"
    rf"X:\s*({number})\s+"
    rf"Y:\s*({number})\s+"
    rf"Z:\s*({number})"
)

matches = re.findall(pattern, pdf_text)

if len(matches) == 0:
    raise ValueError("No measurements found. Check the PDF extraction.")

# Convert extracted values into a NumPy array
data = np.array(matches, dtype=float)

# Separate the three acceleration components
ax = data[:, 0]
ay = data[:, 1]
az = data[:, 2]

print(f"Measurements extracted: {len(data)}")

# --------------------------------------------------
# 2. CREATE TIME ARRAY
# --------------------------------------------------

dt = 0.2  # Measurements taken every 0.2 seconds

time = np.arange(len(data)) * dt

# --------------------------------------------------
# 3. SELECT AXIS FOR INTEGRATION
# --------------------------------------------------

# Change this to "x", "y" or "z" if necessary.

axis_to_integrate = "z"

acceleration_data = {
    "x": ax,
    "y": ay,
    "z": az
}

acceleration = acceleration_data[axis_to_integrate].copy()

# --------------------------------------------------
# 4. GRAVITY CORRECTION
# --------------------------------------------------

# If the sensor's Z-axis points vertically upwards,
# subtract gravity (9.81 m/s^2).

# For horizontal X or Y axes, use zero correction.

if axis_to_integrate == "z":
    acceleration = acceleration - 9.81

# --------------------------------------------------
# 5. INTEGRATE ACCELERATION TO FIND VELOCITY
# --------------------------------------------------

velocity = cumulative_trapezoid(
    acceleration,
    time,
    initial=0
)

# --------------------------------------------------
# 6. INTEGRATE VELOCITY TO FIND DISPLACEMENT
# --------------------------------------------------

displacement = cumulative_trapezoid(
    velocity,
    time,
    initial=0
)

# --------------------------------------------------
# 7. DISPLAY RESULTS
# --------------------------------------------------

print("\nFinal results:")
print(f"Final acceleration: {acceleration[-1]:.4f} m/s^2")
print(f"Final velocity: {velocity[-1]:.4f} m/s")
print(f"Final displacement: {displacement[-1]:.4f} m")

# --------------------------------------------------
# 8. PLOT GRAPHS
# --------------------------------------------------

fig, axes = plt.subplots(3, 1, figsize=(11, 12))

# Acceleration-time graph
axes[0].plot(time, acceleration, marker="o", markersize=3)
axes[0].set_title("Acceleration-Time Graph")
axes[0].set_xlabel("Time (s)")
axes[0].set_ylabel("Acceleration (m/s²)")
axes[0].grid(True)

# Velocity-time graph
axes[1].plot(time, velocity, marker="o", markersize=3)
axes[1].set_title("Velocity-Time Graph")
axes[1].set_xlabel("Time (s)")
axes[1].set_ylabel("Velocity (m/s)")
axes[1].grid(True)

# Displacement-time graph
axes[2].plot(time, displacement, marker="o", markersize=3)
axes[2].set_title("Displacement-Time Graph")
axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("Displacement (m)")
axes[2].grid(True)

plt.tight_layout()
plt.show()
