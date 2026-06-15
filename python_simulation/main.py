import os
import time
import pandas as pd

from datetime import datetime

from sensor_simulator import generate_sensor_data
from virtual_esp32 import VirtualESP32

os.makedirs("../data", exist_ok=True)

csv_file = "../data/sensor_log.csv"

esp = VirtualESP32()

esp.connect_wifi()

while True:

    sensor_data = generate_sensor_data()

    moisture = sensor_data["soil_moisture"]
    temperature = sensor_data["temperature"]
    humidity = sensor_data["humidity"]
    light = sensor_data["light_intensity"]
    water_level = sensor_data["water_level"]

    alerts = []

    pump_status = "OFF"

    if moisture < 30:
        pump_status = "ON"
        alerts.append("Low Soil Moisture Detected")

    if temperature > 40:
        alerts.append("High Temperature Detected")

    if water_level < 20:
        alerts.append("Low Water Level Detected")

    esp.display_sensor_data(
        sensor_data,
        pump_status,
        alerts
    )

    row = {
        "timestamp": datetime.now(),
        "soil_moisture": moisture,
        "temperature": temperature,
        "humidity": humidity,
        "light_intensity": light,
        "water_level": water_level,
        "pump_status": pump_status,
        "alerts": ", ".join(alerts)
    }

    df = pd.DataFrame([row])

    if os.path.exists(csv_file):
        df.to_csv(
            csv_file,
            mode="a",
            header=False,
            index=False
        )
    else:
        df.to_csv(
            csv_file,
            index=False
        )

    time.sleep(5)