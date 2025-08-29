import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("data.csv")

print(">>> حجم البيانات:", data.shape)
print("\n>>> أسماء الأعمدة:", list(data.columns))
print("\n>>> معلومات تفصيلية:")
data.info()

print("\n>>> أول 5 صفوف:")
print(data.head())

print("\n>>> الإحصائيات الوصفية:")
print(data.describe(include="all"))

print("\n>>> عدد القيم المفقودة في كل عمود:")
print(data.isna().sum())

num_features = data.select_dtypes(include=np.number).columns.tolist()


for feature in num_features[:3]:
    plt.figure(figsize=(6,4))
    plt.hist(data[feature].dropna(), bins=20, color="teal", edgecolor="white")
    plt.title(f"Histogram - {feature}")
    plt.xlabel(feature)
    plt.ylabel("Count")
    plt.show()

for feature in num_features[:3]:
    plt.figure(figsize=(6,4))
    sns.boxplot(x=data[feature], color="gold")
    plt.title(f"Boxplot - {feature}")
    plt.show()

if len(num_features) >= 2:
    plt.figure(figsize=(6,4))
    plt.scatter(data[num_features[0]], data[num_features[1]], alpha=0.7, c="purple")
    plt.xlabel(num_features[0])
    plt.ylabel(num_features[1])
    plt.title(f"{num_features[0]} vs {num_features[1]}")
    plt.show()

if len(num_features) > 1:
    corr_matrix = data[num_features].corr()
    plt.figure(figsize=(8,6))
    sns.heatmap(corr_matrix, annot=True, cmap="viridis", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.show()
