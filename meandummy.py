
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_squared_error

X_train = [[1], [2], [3], [4], [5]]
y_train = [10, 12, 14, 16, 18]

X_test = [[6], [7], [8]]
y_actual = [20, 22, 24]

dummy = DummyRegressor(strategy="mean")
dummy.fit(X_train, y_train)

y_pred = dummy.predict(X_test)
print("Predictions:", y_pred)

mse = mean_squared_error(y_actual, y_pred)
print("Mean Squared Error:", mse)


