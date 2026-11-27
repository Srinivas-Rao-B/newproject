
X_train = [1, 2, 3, 4, 5]
y_train = [10, 12, 14, 16, 18]

X_test = [6, 7, 8]

mean_value = sum(y_train) / len(y_train)
print("Mean of y_train:", mean_value)

y_pred = [mean_value for _ in X_test]
print("Predictions:", y_pred)

y_actual = [20, 22, 24]
mse = sum((y_pred[i] - y_actual[i])**2 for i in range(len(y_actual))) / len(y_actual)
print("Mean Squared Error:", mse)

