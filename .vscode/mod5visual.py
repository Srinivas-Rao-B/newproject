import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

# Load dataset (Ensure this path is correct)
df = pd.read_csv("C:/Users/HP/Desktop/naive.csv")

# --------------------------- BAR CHARTS ---------------------------
def bar_chart(attribute):
    # Create the data grouping
    counts = df.groupby([attribute, 'PlayTennis']).size().unstack(fill_value=0)
    
    # Fix: Move figsize inside plot() and remove plt.figure()
    counts.plot(kind='bar', figsize=(6,4)) 
    
    plt.title(f"{attribute} vs Play Tennis")
    plt.xlabel(attribute)
    plt.ylabel("Frequency")
    plt.legend(title="Play Tennis")
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

bar_chart('Outlook')
bar_chart('Temperature')
bar_chart('Humidity')
bar_chart('Wind')


# --------------------------- SCATTER PLOT (Encoded categorical) ---------------------------
le = LabelEncoder()
encoded_df = df.apply(le.fit_transform)

plt.figure(figsize=(6,4))
plt.scatter(encoded_df['Outlook'], encoded_df['Temperature'],
            c=encoded_df['PlayTennis'], cmap='coolwarm')
plt.title("Scatter: Outlook vs Temperature (Colored by PlayTennis)")
plt.xlabel("Outlook (0–2)")
plt.ylabel("Temperature (0–2)")
plt.colorbar(label="0 = No, 1 = Yes")
plt.tight_layout()
plt.show()


# --------------------------- HEATMAP (Correlation) ---------------------------
plt.figure(figsize=(6,4))
plt.imshow(encoded_df.corr(), cmap="Blues", interpolation="nearest")
plt.colorbar()
plt.xticks(range(len(encoded_df.columns)), encoded_df.columns, rotation=45)
plt.yticks(range(len(encoded_df.columns)), encoded_df.columns)
plt.title("Correlation Heatmap of Features")
plt.tight_layout()
plt.show()


result_counts = df['PlayTennis'].value_counts()

plt.figure(figsize=(5,5))
plt.pie(result_counts, labels=result_counts.index, autopct='%1.1f%%', startangle=90)
plt.title("Overall Decision Distribution")
plt.tight_layout()
plt.show()


# --------------------------- FINAL PROBABILITY PLOT ---------------------------
yes_prob = 0.774
no_prob = 0.226

plt.figure(figsize=(5,4))
plt.bar(['Yes', 'No'], [yes_prob, no_prob])
plt.title("Naive Bayes Final Probability Prediction")
plt.ylabel("Probability")
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
