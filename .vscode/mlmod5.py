import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import CategoricalNB
df = pd.read_csv("C:/Users/HP/Desktop/naive.csv")
print("Original Data:\n", df, "\n")

le_features = LabelEncoder()
for col in ['Outlook', 'Temperature', 'Humidity', 'Wind']:
    df[col] = le_features.fit_transform(df[col])

le_target = LabelEncoder()
df['PlayTennis'] = le_target.fit_transform(df['PlayTennis'])

X = df[['Outlook','Temperature','Humidity','Wind']]
y = df['PlayTennis']

model = CategoricalNB()
model.fit(X, y)

test = pd.DataFrame([[0, 2, 1, 0]], columns=['Outlook','Temperature','Humidity','Wind'])
prediction_num = model.predict(test)[0]
prediction_label = le_target.inverse_transform([prediction_num])[0]

print("Encoded Data:\n", df, "\n")
print("Test Instance: {'Outlook': 'Sunny', 'Temperature': 'Cool', 'Humidity': 'Normal', 'Wind': 'Weak'}")
print("Prediction:", prediction_label)
