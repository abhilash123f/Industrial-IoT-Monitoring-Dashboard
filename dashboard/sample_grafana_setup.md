# Grafana Setup

## Import CSV Data

1. Install Grafana and the CSV plugin:
   ```
   grafana-cli plugins install marcusolsson-csv-datasource
   ```

2. Add CSV datasource in Grafana:
   - Go to Configuration > Data Sources
   - Add "CSV" datasource
   - Point to `data/sensor_log.csv` (use absolute path)

3. Import dashboard:
   - Go to Dashboards > Import
   - Upload `sample_dashboard.json`

4. Create panels manually if needed:
   - Query: Filter by sensor column (temp, pressure, vibration)
   - X-axis: timestamp
   - Y-axis: value

The CSV updates in real-time as the server logs data.
