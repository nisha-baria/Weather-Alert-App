import os
import pandas as pd

def save_weather_log(city, temp, humidity, condition):
    """Saves weather data to a CSV file."""
    if not os.path.exists('reports'):
        os.makedirs('reports')
    
    file_path = 'reports/weather_history.csv'
    new_data = pd.DataFrame([[pd.Timestamp.now(), city, temp, humidity, condition]], 
                            columns=["Timestamp", "City", "Temp", "Humidity", "Condition"])
    
    new_data.to_csv(file_path, mode='a', index=False, header=not os.path.exists(file_path))

def get_mock_data(city):
    city_data = {
        "mumbai": {"temp": 30.2, "humidity": 85, "desc": "Humid & Cloudy", "lat": 19.0760, "lon": 72.8777},
        "dahod": {"temp": 38.5, "humidity": 40, "desc": "Hot & Dry", "lat": 22.8333, "lon": 74.2667},
        "ahmedabad": {"temp": 32.5, "humidity": 65, "desc": "Partly Cloudy", "lat": 23.0225, "lon": 72.5714}
    }
    return city_data.get(city.lower(), city_data["ahmedabad"])