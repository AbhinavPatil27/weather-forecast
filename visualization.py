import os
import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("data/weather_data.csv")

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# -----------------------------
# 1. Line Chart - Temperature
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(df["City"], df["Temperature (°C)"], marker="o")
plt.title("Temperature by City")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.tight_layout()
plt.savefig("charts/temperature_line.png")
plt.close()

# -----------------------------
# 2. Bar Chart - Humidity
# -----------------------------
plt.figure(figsize=(8,5))
plt.bar(df["City"], df["Humidity (%)"])
plt.title("Humidity by City")
plt.xlabel("City")
plt.ylabel("Humidity (%)")
plt.tight_layout()
plt.savefig("charts/humidity_bar.png")
plt.close()

# -----------------------------
# 3. Pie Chart - Weather Conditions
# -----------------------------
weather_counts = df["Weather"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(
    weather_counts,
    labels=weather_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Weather Condition Distribution")
plt.savefig("charts/weather_pie.png")
plt.close()

# -----------------------------
# 4. Histogram - Temperature
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Temperature (°C)"], bins=6)
plt.title("Temperature Distribution")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/temperature_histogram.png")
plt.close()

# -----------------------------
# 5. Scatter Plot
# -----------------------------
plt.figure(figsize=(8,5))
plt.scatter(
    df["Temperature (°C)"],
    df["Humidity (%)"]
)
plt.title("Temperature vs Humidity")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.close()

# -----------------------------
# 6. Box Plot
# -----------------------------
plt.figure(figsize=(6,5))
plt.boxplot(df["Temperature (°C)"])
plt.title("Temperature Box Plot")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.savefig("charts/box_plot.png")
plt.close()

print("All charts generated successfully!")