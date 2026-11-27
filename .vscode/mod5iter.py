import pandas as pd
import numpy as np

df = pd.read_csv("C:/Users/HP/Desktop/naive.csv")

print("\n=== FULL DATASET ===")
print(df.to_string(index=False))

print("\n=== UNIQUE VALUES PER FEATURE ===")
for col in df.columns:
    print(f"{col}: {sorted(df[col].unique().tolist())}")

# Priors
total = len(df)
yes_count = len(df[df['PlayTennis'] == 'Yes'])
no_count  = len(df[df['PlayTennis'] == 'No'])
p_yes = yes_count / total
p_no  = no_count / total

print("\n=== CLASS COUNTS & PRIOR PROBABILITIES ===")
print(f"Total records = {total}")
print(f"Yes = {yes_count}  →  P(Yes) = {yes_count}/{total} = {p_yes:.6f}")
print(f"No  = {no_count}   →  P(No)  = {no_count}/{total} = {p_no:.6f}")

# Frequency table for every feature value vs class
features = ['Outlook','Temperature','Humidity','Wind']
print("\n=== FREQUENCY TABLE FOR ALL FEATURES ===")
freq = {f:{} for f in features}
for f in features:
    values = sorted(df[f].unique().tolist())
    print(f"\nFeature: {f}")
    for v in values:
        yes = len(df[(df[f] == v) & (df['PlayTennis'] == 'Yes')])
        no  = len(df[(df[f] == v) & (df['PlayTennis'] == 'No')])
        freq[f][v] = {"Yes": yes, "No": no}
        print(f"  {v}: Yes = {yes}, No = {no}")

print("\n=== CONDITIONAL PROBABILITIES P(feature=value | class) ===")
cond = {f:{} for f in features}
for f in features:
    print(f"\nFeature: {f}")
    for v in freq[f]:
        p_y = freq[f][v]['Yes'] / yes_count if yes_count else 0
        p_n = freq[f][v]['No'] / no_count if no_count else 0
        cond[f][v] = {"Yes": p_y, "No": p_n}
        print(f"  P({f}={v} | Yes) = {freq[f][v]['Yes']}/{yes_count} = {p_y:.6f}")
        print(f"  P({f}={v} | No)  = {freq[f][v]['No']}/{no_count}  = {p_n:.6f}")

test = {'Outlook':'Sunny', 'Temperature':'Cool', 'Humidity':'Normal', 'Wind':'Weak'}
print("\n=== TEST INSTANCE ===")
print(test)

# Unnormalized posterior
print("\n=== POSTERIOR SCORES (UNNORMALIZED) ===")
score_yes = p_yes
score_no = p_no
for f in features:
    score_yes *= cond[f][test[f]]['Yes']
    score_no  *= cond[f][test[f]]['No']

print(f"Score(Yes) = P(Yes) × ∏ P(features|Yes) = {score_yes:.12f}")
print(f"Score(No)  = P(No)  × ∏ P(features|No)  = {score_no:.12f}")

# Normalization
print("\n=== NORMALIZED POSTERIOR PROBABILITIES ===")
total_score = score_yes + score_no
posterior_yes = score_yes / total_score
posterior_no  = score_no / total_score
print(f"P(Yes | Test) = {score_yes:.12f} / {total_score:.12f} = {posterior_yes:.6f}")
print(f"P(No  | Test) = {score_no:.12f} / {total_score:.12f} = {posterior_no:.6f}")

prediction = "Yes" if score_yes > score_no else "No"
print("\n=== FINAL PREDICTION (NAIVE BAYES) ===")
print("Prediction:", prediction)
