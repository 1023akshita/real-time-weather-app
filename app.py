from flask import Flask, jsonify, render_template, request
import mysql.connector
import requests

app = Flask(__name__)

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "weather_db",
}


def get_db_connection():
  return mysql.connector.connect(**DB_CONFIG)


def save_weather_log(city_name, temperature, humidity, wind_speed):
  conn = get_db_connection()
  cursor = conn.cursor()
  query = """
        INSERT INTO weather_logs (city, temperature, humidity, wind_speed)
        VALUES (%s, %s, %s, %s)
    """
  cursor.execute(query, (city_name, temperature, humidity, wind_speed))
  conn.commit()
  cursor.close()
  conn.close()


def fetch_recent_logs(limit=10):
  conn = get_db_connection()
  cursor = conn.cursor(dictionary=True)
  cursor.execute(
      """
        SELECT id, city, temperature, humidity, wind_speed, recorded_at
        FROM weather_logs
        ORDER BY id DESC
        LIMIT %s
    """,
      (limit,),
  )
  rows = cursor.fetchall()
  for row in rows:
    if row.get("recorded_at") is not None:
      row["recorded_at"] = str(row["recorded_at"])
  cursor.close()
  conn.close()
  return rows


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/api/weather", methods=["POST"])
def get_and_log_weather():
  data = request.get_json(silent=True) or {}
  city = (data.get("city") or "").strip()

  if not city:
    return jsonify({"error": "Please enter a city name."}), 400

  geo_url = (
      f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
  )
  geo_response = requests.get(geo_url, timeout=10).json()

  if "results" not in geo_response or not geo_response["results"]:
    return jsonify({"error": f"City '{city}' not found."}), 404

  location = geo_response["results"][0]
  city_name = location["name"]
  lat = location["latitude"]
  lon = location["longitude"]

  weather_url = (
      f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
      "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
  )
  weather_resp = requests.get(weather_url, timeout=10).json()
  current = weather_resp.get("current", {})

  temperature = current.get("temperature_2m")
  humidity = current.get("relative_humidity_2m")
  wind_speed = current.get("wind_speed_10m")

  try:
    save_weather_log(city_name, temperature, humidity, wind_speed)
    logs = fetch_recent_logs(10)
  except mysql.connector.Error as err:
    return jsonify({"error": f"Database error: {err}"}), 500

  return jsonify({
      "weather": {
          "city": city_name,
          "temperature": temperature,
          "humidity": humidity,
          "wind_speed": wind_speed,
      },
      "logs": logs,
  })


@app.route("/api/logs", methods=["GET"])
def get_logs():
  try:
    logs = fetch_recent_logs(10)
    return jsonify({"logs": logs})
  except mysql.connector.Error as err:
    return jsonify({"error": f"Database error: {err}"}), 500


if __name__ == "__main__":
  app.run(debug=True)