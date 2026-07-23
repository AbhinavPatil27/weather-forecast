import streamlit as st
import pandas as pd
import os

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Weather Forecast Dashboard",
    page_icon="🌤",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("🌤 Weather Forecast Dashboard")
st.write("Live Weather Data Analysis using Python, Pandas, Matplotlib & Streamlit")

st.divider()

# -----------------------------
# Load Dataset
# -----------------------------
csv_file = "data/weather_data.csv"

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file)

    # -----------------------------
    # Statistics
    # -----------------------------
    st.subheader("📊 Weather Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Average Temp",
        f"{df['Temperature (°C)'].mean():.1f} °C"
    )

    col2.metric(
        "Maximum Temp",
        f"{df['Temperature (°C)'].max():.1f} °C"
    )

    col3.metric(
        "Minimum Temp",
        f"{df['Temperature (°C)'].min():.1f} °C"
    )

    col4.metric(
        "Average Humidity",
        f"{df['Humidity (%)'].mean():.1f} %"
    )

    st.divider()

    # -----------------------------
    # Dataset
    # -----------------------------
    st.subheader("📋 Weather Dataset")

    st.dataframe(df, use_container_width=True)

    st.divider()

    # -----------------------------
    # Charts
    # -----------------------------
    st.subheader("📈 Data Visualizations")

    chart_files = [
        ("Temperature by City", "charts/temperature_line.png"),
        ("Humidity by City", "charts/humidity_bar.png"),
        ("Weather Distribution", "charts/weather_pie.png"),
        ("Temperature Histogram", "charts/temperature_histogram.png"),
        ("Temperature vs Humidity", "charts/scatter_plot.png"),
        ("Temperature Box Plot", "charts/box_plot.png")
    ]

    for title, file in chart_files:
        if os.path.exists(file):
            st.markdown(f"### {title}")
            st.image(file, use_container_width=True)

    st.divider()

    # -----------------------------
    # Download Button
    # -----------------------------
    st.download_button(
        label="⬇ Download Weather Dataset",
        data=df.to_csv(index=False),
        file_name="weather_data.csv",
        mime="text/csv"
    )

else:
    st.warning("No weather data found. Please run weather_api.py first.")