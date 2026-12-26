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

