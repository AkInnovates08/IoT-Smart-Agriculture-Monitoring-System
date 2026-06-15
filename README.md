# IoT Smart Agriculture Monitoring System

## Project Overview

The IoT Smart Agriculture Monitoring System is a virtual IoT project designed to monitor and manage agricultural conditions using simulated sensors and a virtual ESP32 controller. The system continuously tracks soil moisture, temperature, humidity, light intensity, and water level, then analyzes the collected data to automate irrigation decisions and generate alerts.

This project demonstrates the core concepts of the Internet of Things (IoT), embedded systems, automation, sensor integration, data logging, and dashboard visualization without requiring physical hardware.

The entire solution is implemented using Python, a virtual ESP32 simulation layer, CSV-based data storage, and a Streamlit dashboard.

---

## Problem Statement

Traditional farming often relies on manual field inspections and fixed irrigation schedules, which can result in:

* Water wastage
* Delayed irrigation
* Crop stress due to high temperatures
* Poor monitoring of environmental conditions
* Increased labor requirements

This project addresses these challenges by simulating an intelligent agriculture monitoring system capable of making irrigation decisions based on real-time sensor data.

---

## Objectives

* Simulate an IoT-based smart agriculture system.
* Monitor multiple environmental parameters.
* Automate irrigation decisions using threshold logic.
* Generate alerts for critical conditions.
* Visualize sensor data through an interactive dashboard.
* Maintain historical records for analysis.
* Demonstrate practical IoT architecture for academic and portfolio purposes.

---

## Key Features

### Virtual Sensor Simulation

Simulates:

* Soil Moisture Sensor
* Temperature Sensor
* Humidity Sensor
* Light Intensity Sensor
* Water Level Sensor

### Virtual ESP32 Controller

* Simulates an ESP32 microcontroller
* Processes sensor data
* Executes irrigation logic
* Displays serial-monitor style output

### Smart Irrigation Logic

* Automatically turns the virtual water pump ON when soil moisture falls below a defined threshold.
* Turns the pump OFF when adequate moisture is detected.

### Alert System

Generates alerts for:

* Low Soil Moisture
* High Temperature
* Low Water Level

### Data Logging

Stores sensor readings in CSV format for future analysis.

### Dashboard Visualization

Displays:

* Live sensor values
* Pump status
* Alerts
* Historical trends
* Environmental monitoring statistics

---

## System Architecture

```text
+--------------------------------------------------+
|                 Virtual Sensors                  |
+--------------------------------------------------+
| Soil Moisture | Temperature | Humidity | LDR     |
| Water Level   |                             |
+-------------------------+------------------------+
                          |
                          v
+--------------------------------------------------+
|                Virtual ESP32 Controller          |
+--------------------------------------------------+
| Sensor Processing                                |
| Threshold Evaluation                             |
| Irrigation Decision Logic                        |
| Alert Generation                                 |
+-------------------------+------------------------+
                          |
                          v
+--------------------------------------------------+
|                  Data Processing                 |
+--------------------------------------------------+
| CSV Logging                                      |
| Historical Data Storage                          |
+-------------------------+------------------------+
                          |
                          v
+--------------------------------------------------+
|                 Streamlit Dashboard              |
+--------------------------------------------------+
| Live Monitoring                                  |
| Sensor Analytics                                 |
| Alert Visualization                              |
| Pump Status                                      |
+--------------------------------------------------+
```

---

## Workflow

```text
Virtual Sensors
      |
      v
Sensor Data Generation
      |
      v
Virtual ESP32 Processing
      |
      v
Threshold Evaluation
      |
      +------> Alert Generation
      |
      +------> Pump ON/OFF Decision
      |
      v
CSV Data Logging
      |
      v
Dashboard Visualization
```

---

## Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/

├── python_simulation/
│   ├── sensor_simulator.py
│   ├── virtual_esp32.py
│   └── main.py
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── sensor_log.csv
│
├── images/
│   ├── esp32_board.png
│   ├── soil_sensor.png
│   ├── dht11_sensor.png
│   ├── ldr_sensor.png
│   ├── water_level_sensor.png
│   ├── relay_module.png
│   ├── water_pump.png
│   ├── virtual_hardware_status.png
│   └── esp32_virtual_console.png
│
├── circuit_diagram/
│   ├── smart_agriculture_architecture.png
│   └── smart_agriculture_circuit.png
│
├── docs/
│   ├── hardware_flow.png
│   └── project_report.pdf
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Technologies Used

### Programming Language

* Python 3.x

### Dashboard

* Streamlit

### Data Processing

* Pandas
* NumPy

### Data Storage

* CSV Files

### Simulation

* Virtual Sensors
* Virtual ESP32

### Version Control

* Git
* GitHub

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/IoT-Smart-Agriculture-Monitoring-System.git

cd IoT-Smart-Agriculture-Monitoring-System
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Step 1: Start Sensor Simulation

Open Terminal 1

```bash
cd python_simulation

python main.py
```

Expected Output:

```text
Virtual ESP32 Booting...

WiFi Connected Successfully

Soil Moisture : 22 %
Temperature   : 41 °C
Humidity      : 68 %
Water Level   : 18 %

Pump Status   : ON

Alerts:
- Low Soil Moisture Detected
- High Temperature Detected
- Low Water Level Detected
```

### Step 2: Launch Dashboard

Open Terminal 2

```bash
cd dashboard

streamlit run dashboard.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

## Smart Irrigation Logic

### Pump ON Condition

```python
if soil_moisture < 30:
    pump_status = "ON"
```

### Pump OFF Condition

```python
if soil_moisture >= 30:
    pump_status = "OFF"
```

---

## Alert Conditions

| Condition           | Alert             |
| ------------------- | ----------------- |
| Soil Moisture < 30% | Low Soil Moisture |
| Temperature > 40°C  | High Temperature  |
| Water Level < 20%   | Low Water Level   |

---

## Dashboard Features

The dashboard provides:

* Live sensor monitoring
* Pump state visualization
* Alert display
* Historical data table
* Soil moisture trends
* Temperature trends
* Humidity trends
* Water level trends

---

## Sample Output

| Parameter       | Value   |
| --------------- | ------- |
| Soil Moisture   | 22%     |
| Temperature     | 41°C    |
| Humidity        | 68%     |
| Light Intensity | 742 Lux |
| Water Level     | 18%     |
| Pump Status     | ON      |

Generated Alerts:

```text
Low Soil Moisture Detected
High Temperature Detected
Low Water Level Detected
```


---

## Learning Outcomes

This project demonstrates:

* Internet of Things (IoT) Fundamentals
* Sensor Data Processing
* Embedded Systems Concepts
* Automation Logic
* Smart Irrigation Systems
* Dashboard Development
* Data Logging Techniques
* Python Application Development
* Virtual Device Simulation
* GitHub Project Documentation




---

