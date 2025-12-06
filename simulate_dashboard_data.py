import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

# load CSV
df = pd.read_csv('data/sensor_log.csv')
df['timestamp'] = pd.to_datetime(df['timestamp'])

# separate by sensor type
temp_data = df[df['sensor'] == 'temp']
pressure_data = df[df['sensor'] == 'pressure']
vibration_data = df[df['sensor'] == 'vibration']

# create output folder
os.makedirs('dashboard/screenshots', exist_ok=True)

# plot temperature
plt.figure(figsize=(10, 4))
plt.plot(temp_data['timestamp'], temp_data['value'], color='red', linewidth=1.5)
plt.xlabel('Time')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Trend')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('dashboard/screenshots/temperature_trend.png', dpi=100)
plt.close()

# plot pressure
plt.figure(figsize=(10, 4))
plt.plot(pressure_data['timestamp'], pressure_data['value'], color='blue', linewidth=1.5)
plt.xlabel('Time')
plt.ylabel('Pressure (kPa)')
plt.title('Pressure Trend')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('dashboard/screenshots/pressure_trend.png', dpi=100)
plt.close()

# plot vibration
plt.figure(figsize=(10, 4))
plt.plot(vibration_data['timestamp'], vibration_data['value'], color='green', linewidth=1.5)
plt.xlabel('Time')
plt.ylabel('Vibration (g)')
plt.title('Vibration Trend')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('dashboard/screenshots/vibration_trend.png', dpi=100)
plt.close()

# combined dashboard
fig, axes = plt.subplots(3, 1, figsize=(12, 8))

axes[0].plot(temp_data['timestamp'], temp_data['value'], color='red', linewidth=1.5)
axes[0].set_ylabel('Temp (°C)')
axes[0].grid(True, alpha=0.3)

axes[1].plot(pressure_data['timestamp'], pressure_data['value'], color='blue', linewidth=1.5)
axes[1].set_ylabel('Pressure (kPa)')
axes[1].grid(True, alpha=0.3)

axes[2].plot(vibration_data['timestamp'], vibration_data['value'], color='green', linewidth=1.5)
axes[2].set_ylabel('Vibration (g)')
axes[2].set_xlabel('Time')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('dashboard/screenshots/combined_dashboard.png', dpi=100)
plt.close()

print("Plots saved to dashboard/screenshots/")
