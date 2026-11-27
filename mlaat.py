# ============================================
# STEP 1: Import Libraries
# ============================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# ============================================
# STEP 2: Load and Clean Data
# ============================================
df = pd.read_csv("C:/Users/HP/Downloads/titanic.csv")

# Handle missing values
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Fare'].fillna(df['Fare'].median(), inplace=True)
df.drop(columns=['Cabin', 'Ticket', 'Name'], inplace=True)

# Encode categorical data
label_enc = LabelEncoder()
df['Sex'] = label_enc.fit_transform(df['Sex'])  # male=1, female=0
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
df['Embarked'] = label_enc.fit_transform(df['Embarked'])

# ============================================
# STEP 3: Define Features & Target
# ============================================
X = df[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked']]
y = df['Survived']

# Split data (take subset of 300 samples for demonstration)
X_sample = X.sample(400, random_state=42)
y_sample = y.loc[X_sample.index]

X_train, X_test, y_train, y_test = train_test_split(X_sample, y_sample, test_size=0.2, random_state=42)

# Scale the data
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ============================================
# STEP 4: Fit Logistic Regression Model
# ============================================
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

# Predictions
y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1]

# ============================================
# STEP 5: Model Evaluation
# ============================================
print("Accuracy:", round(accuracy_score(y_test, y_pred)*100, 2), "%")
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# ============================================
# STEP 6: Visualizing Actual Data Distributions
# ============================================

# Gender vs Survival
plt.figure(figsize=(6,4))
df.groupby('Sex')['Survived'].mean().plot(kind='bar', color=['pink','lightblue'], edgecolor='black')
plt.title("Survival Rate by Gender")
plt.ylabel("Survival Probability")
plt.xticks([0,1], ['Female','Male'], rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

# Class vs Survival
plt.figure(figsize=(6,4))
df.groupby('Pclass')['Survived'].mean().plot(kind='bar', color=['gold','silver','saddlebrown'], edgecolor='black')
plt.title("Survival Rate by Passenger Class")
plt.ylabel("Survival Probability")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

# Age vs Survival Scatter
plt.figure(figsize=(8,5))
plt.scatter(df['Age'], df['Survived'], alpha=0.5, c=df['Sex'], cmap='coolwarm', edgecolor='k')
plt.title("Age vs Survival (Colored by Gender)")
plt.xlabel("Age")
plt.ylabel("Survived (1=Yes, 0=No)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

# Fare vs Survival
plt.figure(figsize=(8,5))
plt.scatter(df['Fare'], df['Survived'], alpha=0.6, c=df['Pclass'], cmap='plasma', edgecolor='k')
plt.title("Fare vs Survival (Colored by Class)")
plt.xlabel("Fare")
plt.ylabel("Survived (1=Yes, 0=No)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

# ============================================
# STEP 7: Probability Curve by Gender
# ============================================
gender_data = X_test.copy()
gender_data['Gender'] = gender_data['Sex'].map({0:'Female',1:'Male'})
gender_prob = pd.DataFrame({'Gender': gender_data['Gender'], 'Probability': y_prob})

avg_prob = gender_prob.groupby('Gender')['Probability'].mean()

plt.figure(figsize=(7,4))
plt.plot(avg_prob.index, avg_prob.values, marker='o', color='blue', linewidth=2)
plt.title("Survival Probability Curve by Gender")
plt.ylabel("Average Survival Probability")
plt.xlabel("Gender")
plt.grid(True, linestyle='--', alpha=0.6)
for i, val in enumerate(avg_prob.values):
    plt.text(i, val + 0.02, f"{val*100:.1f}%", ha='center', fontsize=10)
plt.show()

# ============================================
# STEP 8: Plot Final Predictions (Yes/No)
# ============================================
plt.figure(figsize=(10,4))
plt.plot(range(len(y_pred)), y_pred, color='green', linewidth=2, label="Predicted (1=Survived, 0=Not)")
plt.title("Survival Predictions for 419 Sample Passengers")
plt.xlabel("Passenger Index")
plt.ylabel("Survival Prediction")
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.show()

# ============================================
# STEP 9: Print Instincts Summary
# ============================================
print("\n===== SURVIVAL INSIGHTS =====")
print("• Females → High survival rate (>70%)")
print("• Males → Low survival rate (<25%)")
print("• 1st Class → High probability of survival")
print("• 3rd Class → Lowest probability of survival")
print("• Children (Age < 15) → Higher chance of survival")
print("• Higher Fare → More likely to survive")