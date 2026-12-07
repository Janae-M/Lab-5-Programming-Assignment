"""
Map Global Fire Data
Janae Mireles
Program that reads the world_fires_1_day.csv file and plots the fire data on an interactive world map using plotly.
December 6th, 2026
"""

import plotly.express as ex
import csv

lons = []
lats = []
brightness = []
dates = []

with open("world_fires_1_day.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    
    for index, row in enumerate(reader):
        if index >= 1000:
            break
        
        try:
            lon = float(row["longitude"])
            lat = float(row["latitude"])
            bright = float(row["brightness"])
            date = row["acq_date"]
        except (ValueError, TypeError,KeyError):
            continue
        else:
            lons.append(lon)
            lats.append(lat)
            brightness.append(bright)
            dates.append(date)

fig = ex.scatter_geo(
    lon=lons,
    lat=lats,
    color=brightness,
    hover_name=dates,
    color_continuous_scale="YlOrRd",
    labels={"color": "Brightness", "hover_name": "Acquisition Date"},
    title="Global Fires"
)

fig.write_html("global_fires.html")