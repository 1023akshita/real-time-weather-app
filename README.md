# Real-Time Weather App (Python + MySQL)

A command-line Python application that fetches live city weather data using the **Open-Meteo Geocoding and Forecast APIs** (no API key required) and logs records into a local **MySQL** database (`weather_db.weather_logs`) via **XAMPP**.

## Features
- Queries latitude and longitude by city name via Open-Meteo Geocoding API
- Fetches current **temperature (°C)**, **humidity (%)**, and **wind speed (km/h)**
- Stores logs with automatic timestamps in `weather_db.weather_logs`

## Database Schema (`weather_db`)
- Table: `weather_logs`
- Columns: `id`, `city`, `temperature`, `humidity`, `wind_speed`, `recorded_at`

## Setup & Usage
1. Start **Apache** and **MySQL** in XAMPP and create database `weather_db` with table `weather_logs`.
2. Install dependencies:
   ```bash
   pip install requests mysql-connector-python
   ```bash
   py weather_xampp.py
   ```
   
