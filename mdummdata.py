
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

data_subset = pd.read_csv("C:/Users/HP/Downloads/mlopen.csv")
data= data_subset.iloc[:50, :2]

print("Dataset Preview:\n", data.head())
print("\nColumns:", list(data.columns))

X = data[['f1']]
y = data['f2']         

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

dummy = DummyRegressor(strategy="mean")
dummy.fit(X_train, y_train)

y_pred = dummy.predict(X_test)
mse = mean_squared_error(y_test, y_pred)

print("\nMean of y_train:", y_train.mean())
print("Predictions:", y_pred)
print("Actual Values:", list(y_test))
print("Mean Squared Error:", mse)

