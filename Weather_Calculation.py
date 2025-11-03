import pandas as pd
df=pd.read_csv('weather_dataset.csv')
print(df.head())
df=pd.read_csv('weather_dataset.csv')
if df.isnull().values.any():
   print("Null values found:\n")
   print(df.isnull.sum())
else:
   print("No null values")
   if df.isnull().values.any():
      print("Null values found! Filling with the Column Mean \n")
      print("Before Filling :\n",df.isnull.sum())
      df=df.fillna(df.mean())
   else:
      print("no null values")

      df["weather"].value_counts()
df["weather"]=df["weather"].str.capitalize()
print(df["weather"].value_counts())

Rainy_days=df[df["weather"]=="rain"]
print(Rainy_days)

df = df[df["temp_max"] <=40]
print(df)

df["wind"]=df["wind"] +5
print(df)

df["Mean Temperature"] = (df["temp_max"] + df["temp_min"]) / 2
mean_temp_by_weather = df.groupby("weather")["Mean Temperature"].mean()
print(mean_temp_by_weather)

import matplotlib.pyplot as plt

df["date"] = pd.to_datetime(df["date"])
plt.plot(df["date"], df["temp_max"], label="Max Temperature (°C)", color="red")
plt.plot(df["date"], df["precipitation"], label="Precipitation (mm)", color="blue")
plt.title("Temperature and Precipitation Trends Over Time")
plt.xlabel("date")
plt.ylabel("Values")
plt.show()

df["date"] = pd.to_datetime(df["date"])
start_date = "2014-01-01"
end_date = "2014-05-01"
filtered_df =df[(df["date"]>= start_date) & (df["date"] <= end_date)]
print(filtered_df)