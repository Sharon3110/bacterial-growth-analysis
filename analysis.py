import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("growth_data.csv")

# Display basic info
print("Data Preview:")
print(data.head())

# Basic statistics
print("\nStatistics:")
print(data.describe())

# Plot growth curve
plt.plot(data["Time"], data["OD600"], marker='o')
plt.title("Bacterial Growth Curve")
plt.xlabel("Time (hours)")
plt.ylabel("OD600")
plt.grid()

# Save figure
plt.savefig("growth_curve.png")

# Show plot
plt.show()
