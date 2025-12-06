# Industrial IoT Monitoring Dashboard

Real-time monitoring system for industrial sensors using MQTT, Node.js, and Grafana.

## System Overview

The device simulator mimics an ESP32 publishing temperature, pressure, and vibration data every second over MQTT. The Node.js server subscribes to these topics and logs everything to CSV. Grafana reads the CSV file to visualize trends in real-time.

## Components

**Device Simulator** (`device_simulator/`)  
Python script that publishes sensor readings to MQTT topics: `plant/temp`, `plant/pressure`, `plant/vibration`

**Server** (`server/`)  
Node.js backend that subscribes to MQTT and writes data to `data/sensor_log.csv`

**Dashboard** (`dashboard/`)  
Grafana setup instructions and sample dashboard config

## Running the Project

1. Start MQTT broker (Mosquitto):
   ```
   mosquitto
   ```

2. Start the Node.js server:
   ```
   cd server
   npm install
   npm start
   ```

3. Run the device simulator:
   ```
   cd device_simulator
   pip install paho-mqtt
   python simulate_device.py
   ```

4. Setup Grafana (optional):
   - Follow instructions in `dashboard/sample_grafana_setup.md`
   - Import `sample_dashboard.json`

5. Generate visualization plots:
   ```
   pip install pandas matplotlib
   python simulate_dashboard_data.py
   ```
   Plots are saved to `dashboard/screenshots/`

Data gets logged to `data/sensor_log.csv` automatically.
