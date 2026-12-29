import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sensors.csv")

# plt.plot(data["time"], data["depth"], label="Depth")
# # plt.scatter(data["time"], data["temperature"])
# plt.legend()

# plt.xlabel("Time, s")
# plt.ylabel("Depth, m")

# plt.title("Depth over Time")

# plt.grid()

# plt.savefig("depth.png")

# plt.show()

plt.plot(data["time"], data["speed"], label="Speed")
# plt.scatter(data["time"], data["temperature"])
plt.legend()

plt.xlabel("Time, s")
plt.ylabel("Speed, m/s")

plt.title("Speed over Time")

plt.grid()

plt.savefig("speed.png")

plt.show()
