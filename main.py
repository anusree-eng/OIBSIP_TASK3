import tkinter as tk
from tkinter import messagebox
import random

# ---------------- WEATHER DATA ---------------- #

weather_data = {
    "Hyderabad": {
        "temp": "32°C",
        "weather": "Sunny ☀",
        "humidity": "45%",
        "wind": "12 km/h"
    },

    "Visakhapatnam": {
        "temp": "29°C",
        "weather": "Cloudy ☁",
        "humidity": "65%",
        "wind": "10 km/h"
    },

    "Delhi": {
        "temp": "36°C",
        "weather": "Hot 🔥",
        "humidity": "35%",
        "wind": "15 km/h"
    },

    "Mumbai": {
        "temp": "30°C",
        "weather": "Rainy 🌧",
        "humidity": "78%",
        "wind": "18 km/h"
    },

    "Chennai": {
        "temp": "33°C",
        "weather": "Humid 🌤",
        "humidity": "70%",
        "wind": "14 km/h"
    }
}

# ---------------- GET WEATHER ---------------- #

def get_weather():

    city = city_entry.get().strip()

    if city == "":
        messagebox.showerror("Error", "Please enter city name!")
        return

    city = city.title()

    if city in weather_data:

        data = weather_data[city]

        result = f"""
📍 City: {city}

🌡 Temperature: {data['temp']}

☁ Weather: {data['weather']}

💧 Humidity: {data['humidity']}

🌪 Wind Speed: {data['wind']}
"""

        result_label.config(text=result)

    else:

        # Random weather for unknown cities

        temperatures = ["25°C", "28°C", "30°C", "34°C"]
        weathers = ["Sunny ☀", "Cloudy ☁", "Rainy 🌧", "Stormy ⛈"]
        humidity = ["40%", "55%", "70%", "80%"]
        wind = ["10 km/h", "12 km/h", "15 km/h"]

        result = f"""
📍 City: {city}

🌡 Temperature: {random.choice(temperatures)}

☁ Weather: {random.choice(weathers)}

💧 Humidity: {random.choice(humidity)}

🌪 Wind Speed: {random.choice(wind)}
"""

        result_label.config(text=result)


# ---------------- CLEAR FUNCTION ---------------- #

def clear_data():

    city_entry.delete(0, tk.END)

    result_label.config(text="")


# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()

root.title("Advanced Weather App")
root.geometry("700x650")
root.config(bg="#0F172A")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="🌤 Advanced Weather App",
    font=("Arial", 26, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)

title.pack(pady=20)

# ---------------- FRAME ---------------- #

frame = tk.Frame(
    root,
    bg="#1E293B",
    padx=30,
    pady=30
)

frame.pack(pady=20)

# ---------------- CITY INPUT ---------------- #

city_label = tk.Label(
    frame,
    text="Enter City Name",
    font=("Arial", 15, "bold"),
    bg="#1E293B",
    fg="white"
)

city_label.grid(row=0, column=0, pady=15)

city_entry = tk.Entry(
    frame,
    font=("Arial", 15),
    width=25
)

city_entry.grid(row=0, column=1, pady=15)

# ---------------- BUTTON FRAME ---------------- #

button_frame = tk.Frame(root, bg="#0F172A")

button_frame.pack(pady=15)

# ---------------- SEARCH BUTTON ---------------- #

search_btn = tk.Button(
    button_frame,
    text="Get Weather",
    font=("Arial", 14, "bold"),
    bg="#0EA5E9",
    fg="white",
    padx=20,
    pady=10,
    command=get_weather
)

search_btn.grid(row=0, column=0, padx=15)

# ---------------- CLEAR BUTTON ---------------- #

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 14, "bold"),
    bg="#EF4444",
    fg="white",
    padx=20,
    pady=10,
    command=clear_data
)

clear_btn.grid(row=0, column=1, padx=15)

# ---------------- RESULT LABEL ---------------- #

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 16),
    bg="#0F172A",
    fg="white",
    justify="left"
)

result_label.pack(pady=30)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    root,
    text="Developed by Bayana Anusree",
    font=("Arial", 11),
    bg="#0F172A",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

# ---------------- RUN APP ---------------- #

root.mainloop()