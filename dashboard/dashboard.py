import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    layout="wide"
)

st.title("IoT Smart Agriculture Monitoring Dashboard")

try:

    df = pd.read_csv("../data/sensor_log.csv")

    latest = df.iloc[-1]

    st.subheader("Current Sensor Status")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Soil Moisture",
        f"{latest['soil_moisture']} %"
    )

    col2.metric(
        "Temperature",
        f"{latest['temperature']} °C"
    )

    col3.metric(
        "Humidity",
        f"{latest['humidity']} %"
    )

    st.subheader("Virtual Hardware Status")

    st.success("ESP32 : ONLINE")

    st.write(
        f"Pump Status : {latest['pump_status']}"
    )

    st.write(
        f"Water Level : {latest['water_level']} %"
    )

    st.write(
        f"Light Intensity : {latest['light_intensity']} Lux"
    )

    st.subheader("Alerts")

    if latest["alerts"]:
        st.warning(latest["alerts"])
    else:
        st.success("No Alerts")

    st.subheader("Recent Sensor Data")

    st.dataframe(df.tail(20))

    st.subheader("Soil Moisture Trend")

    st.line_chart(df["soil_moisture"])

    st.subheader("Temperature Trend")

    st.line_chart(df["temperature"])

    st.subheader("Humidity Trend")

    st.line_chart(df["humidity"])

    st.subheader("Water Level Trend")

    st.line_chart(df["water_level"])

except Exception as e:

    st.error(
        "No sensor data found. Run main.py first."
    )