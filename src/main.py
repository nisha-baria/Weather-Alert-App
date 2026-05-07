import os
import requests
import pandas as pd
import datetime
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.align import Align

# Initialize Rich Console
console = Console()

# .env file load
load_dotenv()
API_KEY = os.getenv('WEATHER_API_KEY')

def generate_trend_graph():
    """Generates a high-quality trend graph."""
    report_file = "reports/weather_history.csv"
    if os.path.exists(report_file):
        df = pd.read_csv(report_file)
        if len(df) > 1:
            df_recent = df.tail(10)
            plt.figure(figsize=(10, 5))
            plt.plot(df_recent['Timestamp'], df_recent['Temp'], marker='o', color='#E94560', linewidth=3)
            plt.fill_between(df_recent['Timestamp'], df_recent['Temp'], color='#E94560', alpha=0.2)
            plt.title('Weather Analytics - Temperature Trend', fontsize=14, fontweight='bold')
            plt.xticks(rotation=45)
            plt.grid(True, linestyle='--', alpha=0.5)
            plt.tight_layout()
            
            if not os.path.exists('reports'): os.makedirs('reports')
            plt.savefig('reports/weather_trend_graph.png')

def process_weather_logic(city, temp, humidity, weather_desc):
    # --- DYNAMIC THEMING ---
    if temp > 40:
        theme_color, icon, advice = "bold red", "🔥", "CRITICAL: Extreme Heatwave! Drink water & stay indoors."
    elif "rain" in weather_desc.lower():
        theme_color, icon, advice = "bold blue", "☔", "ADVISORY: Rain detected. Keep an umbrella handy."
    else:
        theme_color, icon, advice = "bold green", "✅", "NORMAL: Weather is pleasant. Enjoy your day!"

    # --- UI RENDERING ---
    header_text = Text(f"\n{icon}  WEATHER INSIGHTS PRO: {city.upper()}  {icon}", style="bold white on blue")
    console.print(Align.center(header_text))

    # Metrics Table with brighter colors
    table = Table(show_header=True, header_style="bold white on magenta", box=None, padding=(0, 2))
    table.add_column("METRIC", justify="right", style="bold cyan")
    table.add_column("VALUE", justify="left", style="bold yellow")
    
    table.add_row("🌡️  Temperature", f"{temp}°C")
    table.add_row("💧  Humidity", f"{humidity}%")
    table.add_row("☁️  Condition", weather_desc.capitalize())
    table.add_row("🕒  Last Updated", datetime.datetime.now().strftime("%H:%M:%S"))
    
    console.print(Align.center(table))

    # Pro Tip Panel - Fixed color issue
    console.print(Align.center(Panel(advice, title="[bold white]💡 ACTIONABLE ADVICE", border_style=theme_color, width=65)))

    # --- LOGGING & GRAPH ---
    if not os.path.exists('reports'): os.makedirs('reports')
    report_file = "reports/weather_history.csv"
    new_entry = {
        "Timestamp": [datetime.datetime.now().strftime("%m/%d %H:%M")],
        "City": [city.capitalize()],
        "Temp": [temp],
        "Condition": [weather_desc],
        "Alert": [advice]
    }
    pd.DataFrame(new_entry).to_csv(report_file, mode='a', index=False, header=not os.path.isfile(report_file))
    generate_trend_graph()
    console.print(f"\n[italic green]✔ Report & Analytics Graph updated in 'reports/' folder.[/]\n")

def get_weather(city, simulation=False):
    if simulation:
        console.print("[bold yellow]🛠️  SIMULATION MODE ACTIVE[/]", justify="center")
        process_weather_logic(city, 42, 85, "heavy intensity rain")
    else:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        try:
            with console.status("[bold green]Connecting to Weather Satellite..."):
                r = requests.get(url)
            if r.status_code == 200:
                d = r.json()
                process_weather_logic(city, d['main']['temp'], d['main']['humidity'], d['weather'][0]['description'])
            else:
                console.print(Panel(f"❌ Error: {r.json().get('message', 'Check API Key')}", style="bold red"))
        except Exception as e:
            console.print(f"[bold red]❌ Connection Error: {e}[/]")

if __name__ == "__main__":
    welcome_art = """
    __      __             _   _               
    \ \    / /            | | | |              
     \ \  / /__  __ _ _ __| |_| |__   ___ _ __ 
      \ \/ / _ \/ _` | '__| __| '_ \ / _ \ '__|
       \  /  __/ (_| | |  | |_| | | |  __/ |   
        \/ \___|\__,_|_|   \__|_| |_|\___|_|   
    """
    console.print(f"[bold blue]{welcome_art}[/]")
    console.print(Panel.fit("Created by Nisha Baria | Weather Analysis Suite v2.0", style="bold cyan"))
    
    city = console.input("\n[bold yellow]📍 Enter City Name:[/bold yellow] ")
    mode = console.input("[bold yellow]🚀 Run Simulation? (y/n):[/bold yellow] ").lower()
    get_weather(city, simulation=(mode == 'y'))