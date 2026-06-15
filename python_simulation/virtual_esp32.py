class VirtualESP32:

    def __init__(self):
        self.device_name = "ESP32-SmartFarm"

    def connect_wifi(self):
        print("\n===================================")
        print(" Virtual ESP32 Booting...")
        print(" Device:", self.device_name)
        print(" WiFi Connected Successfully")
        print("===================================\n")

    def display_sensor_data(self, data, pump_status, alerts):

        print("===================================")
        print("        ESP32 SERIAL MONITOR")
        print("===================================")

        print(f"Soil Moisture : {data['soil_moisture']} %")
        print(f"Temperature   : {data['temperature']} °C")
        print(f"Humidity      : {data['humidity']} %")
        print(f"Light Level   : {data['light_intensity']} Lux")
        print(f"Water Level   : {data['water_level']} %")

        print(f"\nPump Status   : {pump_status}")

        if alerts:
            print("\nAlerts:")
            for alert in alerts:
                print("•", alert)

        print("===================================\n")