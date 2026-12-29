
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Загружаем данные
data = pd.read_csv("sensors.csv")

# 2. Выбираем признаки и целевую переменную
X = data[["depth"]]
y = data["temperature"]

# 3. Разделяем данные на обучение и проверку
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Создаём модель
model = LinearRegression()

# 5. Обучаем модель
model.fit(X_train, y_train)

# 6. Предсказываем температуру на глубине 30 м
prediction = model.predict([[30]])

print("Temperature at 30 m:", prediction[0])

# 7. Выводим коэффициенты
print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)

# 8. Проверяем модель на тестовых данных
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)

print("MSE:", mse)

# 9. Строим график
plt.scatter(X["depth"], y, label="Actual data")

plt.plot(
    X["depth"].sort_values(),
    model.predict(X["depth"].sort_values().to_frame()),
    color="red",
    label="Linear Regression"
)

plt.xlabel("Depth, m")
plt.ylabel("Temperature, C")
plt.title("Temperature Prediction by Depth")

plt.legend()
plt.grid()

plt.savefig("prediction.png")
plt.show()
