import streamlit as st
import requests
import pandas as pd
import os
import plotly.graph_objects as go
import plotly.express as px
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('WEATHER_API_KEY')

st.set_page_config(page_title="Weather Analytics Pro", page_icon="🌦️", layout="wide")

st.title("🌦️ Advanced Weather Analytics Dashboard")
st.markdown(f"Professional Weather Suite")

# Sidebar
st.sidebar.header("📍 Settings")
city = st.sidebar.text_input("Enter City Name", "Ahmedabad")
# --- NEW OPTION ---
use_mock = st.sidebar.checkbox("Use Sample data", value=True)

if st.sidebar.button("Fetch Weather Insights"):
    if use_mock:
        # Sample Data if API is not work
        temp, humidity, desc = 32.5, 65, "Partly Cloudy"
        lat, lon = 23.0225, 72.5714 # Ahmedabad coords
        success = True
    else:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            temp, humidity, desc = data['main']['temp'], data['main']['humidity'], data['weather'][0]['description']
            lat, lon = data['coord']['lat'], data['coord']['lon']
            success = True
        else:
            st.error("❌ API key is not active")
            success = False

    if success:
        # Metrics Display
        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temp", f"{temp}°C")
        col2.metric("💧 Humidity", f"{humidity}%")
        col3.metric("☁️ Condition", desc.title())

        # Visuals
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            fig = go.Figure(go.Indicator(mode="gauge+number", value=temp, title={'text': "Temperature"},
                                         gauge={'axis': {'range': [None, 50]}, 'bar': {'color': "orange"}}))
            st.plotly_chart(fig, use_container_width=True)
        with c2:
            st.map(pd.DataFrame({'lat': [lat], 'lon': [lon]}))

        # Save to History
        if not os.path.exists('reports'): os.makedirs('reports')
        new_data = pd.DataFrame([[pd.Timestamp.now(), city, temp, humidity, desc]], 
                                columns=["Timestamp", "City", "Temp", "Humidity", "Condition"])
        new_data.to_csv('reports/weather_history.csv', mode='a', index=False, header=not os.path.exists('reports/weather_history.csv'))

# --- GRAPH SECTION ---
if os.path.exists('reports/weather_history.csv'):
    st.divider()
    df = pd.read_csv('reports/weather_history.csv')
    st.subheader("📈 Temperature Trends")
    fig_line = px.line(df, x="Timestamp", y="Temp", color="City", markers=True)
    st.plotly_chart(fig_line, use_container_width=True)