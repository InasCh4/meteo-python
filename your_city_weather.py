import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------- 1) Fonction pour la météo actuelle ----------
def get_weather(latitude, longitude):
    # Météo actuelle (température et vent)
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,wind_speed_10m"
    )
    data = response.json()
    return data["current"]["temperature_2m"]

# ---------- 2) Demander la ville + lat/lon à l'utilisateur ----------
city_name = input("Entrez le nom de votre ville : ")
latitude = float(input("Entrez la latitude : "))
longitude = float(input("Entrez la longitude : "))

# Afficher la température actuelle avec la fonction get_weather
current_temp = get_weather(latitude, longitude)
print(f"Température actuelle à {city_name} : {current_temp}°C")

# ---------- 3) Calcul des dates pour la dernière semaine ----------
today = datetime.now()
week_ago = today - timedelta(days=7)

start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# ---------- 4) Récupérer les données journalières pour cette ville ----------
url = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={latitude}&longitude={longitude}"
    f"&start_date={start_date}&end_date={end_date}"
    "&daily=temperature_2m_max,temperature_2m_min"
    "&timezone=auto"
)

response = requests.get(url)
data = response.json()

print("Données brutes de l'API :")
print(data)

# ---------- 5) Mettre les données dans un DataFrame pandas ----------
daily_data = data["daily"]

df = pd.DataFrame({
    "date":      daily_data["time"],
    "max_temp":  daily_data["temperature_2m_max"],
    "min_temp":  daily_data["temperature_2m_min"],
})

df["date"] = pd.to_datetime(df["date"])

print("\nDataFrame :")
print(df)

# ---------- 6) Visualiser avec matplotlib ----------
plt.figure(figsize=(10, 6))
plt.plot(df["date"], df["max_temp"], marker="o", label="Max Temp")
plt.plot(df["date"], df["min_temp"], marker="o", label="Min Temp")

plt.xlabel("Date")
plt.ylabel("Température (°C)")
plt.title(f"Météo de {city_name} - 7 derniers jours")
plt.legend()

plt.xticks(rotation=45)
plt.tight_layout()

# Sauvegarde du graphique
plt.savefig("weather_chart.png")
plt.show()

# ---------- 7) Sauvegarder les données en CSV ----------
if not os.path.exists("data"):
    os.makedirs("data")

csv_path = f"data/{city_name.lower().replace(' ', '_')}_weather.csv"
df.to_csv(csv_path, index=False)

print(f"Les données ont été enregistrées dans {csv_path}")
