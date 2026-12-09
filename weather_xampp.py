import mysql.connector
import requests

# 1. Get city name from user
city = input("Enter city name (e.g., Indore): ").strip()

# 2. Fetch latitude and longitude using Open-Meteo Geocoding API (no API key needed)
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
geo_response = requests.get(geo_url).json()

if "results" not in geo_response:
  print(f"City '{city}' not found. Please try another city.")
  exit()

location = geo_response["results"][0]
city_name = location["name"]
lat = location["latitude"]
lon = location["longitude"]

# 3. Fetch live weather data from Open-Meteo Weather API
weather_url = (
    f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
    "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
)
weather_data = requests.get(weather_url).json()["current"]

temperature = weather_data["temperature_2m"]
humidity = weather_data["relative_humidity_2m"]
wind_speed = weather_data["wind_speed_10m"]

print(f"\nLive Weather in {city_name}:")
print(f"Temperature: {temperature} °C")
print(f"Humidity:    {humidity} %")
print(f"Wind Speed:  {wind_speed} km/h")

# 4. Connect to XAMPP MySQL and insert the record into weather_db.weather_logs
try:
  conn = mysql.connector.connect(
      host="127.0.0.1",
      user="root",
      password="",  # Default XAMPP MySQL password is empty
      database="weather_db",
  )
  cursor = conn.cursor()

  query = """
    INSERT INTO weather_logs (city, temperature, humidity, wind_speed)
    VALUES (%s, %s, %s, %s)
    """
  cursor.execute(query, (city_name, temperature, humidity, wind_speed))
  conn.commit()

  print("\nSaved to MySQL database (weather_db -> weather_logs) successfully!")

except mysql.connector.Error as err:
  print(f"\nDatabase error: {err}")

finally:
  if "conn" in locals() and conn.is_connected():
    cursor.close()
    conn.close()