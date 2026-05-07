# 🌦️ Weather Insights Pro: Real-Time Analytics Dashboard

## 📌 Overview
**Weather Insights Pro** is a professional-grade analytics dashboard designed to fetch and visualize real-time meteorological data. Moving beyond basic terminal scripts, this project utilizes a modern web interface to provide actionable weather insights, geographical tracking, and historical trend analysis.

## ✨ Key Features
- **Real-Time Data Fetching:** Integrated with **OpenWeatherMap API** for live global weather updates.
- **Interactive Visualizations:**
  - **Dynamic Gauges:** Real-time temperature intensity monitoring.
  - **Geographical Mapping:** Instant city location tracking via interactive maps.
  - **Trend Analysis:** Visualizing temperature fluctuations over time using `Plotly`.
- **Automated Data Logging:** Every search is logged into a structured `CSV` report for future analysis.
- **Fail-Safe Simulation Mode:** Integrated mock-data toggle to demonstrate UI/UX capabilities even during API downtime.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Web Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Interactive Graphics:** Plotly, Matplotlib
- **API Management:** Requests, Dotenv (for secure environment variables)

## 📸 Project Preview
![Weather Dashboard Preview](./images/dashboard_preview.png)

## 🚀 Project Access
To experience the dashboard locally, ensure Python is installed on your system.
1. Download the source files and navigate to the project directory.
2. Install the necessary libraries using the `requirements.txt` file.
3. Configure your unique OpenWeather API Key in the environment settings.
4. Run `streamlit run app.py` to launch the interactive dashboard in your browser.

## 🛠️ Technical Implementation
- **Environment Management:** Secured API credentials using `python-dotenv` to prevent unauthorized access.
- **Modular Design:** Segregated core logic and utility functions for better maintainability.
- **Automated Reporting:** Implemented a logging system that updates localized CSV files in real-time.