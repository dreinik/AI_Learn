import pandas as pd

data = {
    "engine": ["BMW", "Audi", "Mercedes", "BMW", "Audi"],
    "temperature": [90, 95, 105, 88, None],
    "rpm": [800, 900, 1100, 750, 850],
    "fuel_consumption": [8.5, 9.2, 12.1, 8.0, 9.0]
}

df = pd.DataFrame(data)

# print(df)

# print(df.head(3))
# print(df.describe())
# print(df["temperature"])
# print(df[["engine", "temperature"]])

hot_engines = df[df["temperature"] > 90]
high_rpm_engines = df[df["rpm"] > 800]
bmw_engines = df[df["engine"] == "BMW"]
hot_and_high_rpm_engines = df[(df["temperature"] > 90) & (df["rpm"] > 800)]

# print(hot_engines)
# print(high_rpm_engines)
# print(bmw_engines)
# print(hot_and_high_rpm_engines)

# print(df.isna())

# print(df.isna().sum())
# df_clean = df.dropna()
# print(df_clean)

df_engines = pd.read_csv("engines.csv")

# print(df_engines)
# print(df_engines.describe())

data = {
    "time": [1, 2, 3, 4, 5],
    "depth": [10, 12, 15, 20, 25],
    "temperature": [18.5, 18.7, 19.1, 19.5, 21.0],
    "speed": [1.2, 1.3, 1.4, 1.5, 1.7]
}

df_sensors = pd.DataFrame(data)
df_sensors.to_csv("sensors.csv", index=False)
# print(df_sensors.head(5))
# print(df_sensors["temperature"].mean())
# print(df_sensors["depth"].max())
# print(df_sensors["speed"].min())
# print(df_sensors[df_sensors["temperature"] > 19.0])

