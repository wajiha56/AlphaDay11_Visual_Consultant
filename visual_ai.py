import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

print("--- Initializing AI Visualizer ---")

# 1. Load the Business Data (From Day 9)
df = pd.read_csv('smart_sales_data.csv')

# 2. Calculate the Correlation
correlation_matrix = df.corr()

# 3. Draw the Executive Heatmap
plt.figure(figsize=(8, 6))  # Canvas size
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=2)

# 4. Add Titles and Show the Chart
plt.title('Business Driver Correlation Heatmap', fontsize=14, fontweight='bold')
plt.show()

print("Heatmap generated successfully for the client.")