import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Veri setini yükleme
df = pd.read_csv("data/ai4i2020.csv")

# Genel veri bilgileri
print("Veri Seti Özeti")
print(df.describe())

# Toplam makine arızası #
total_failures = df["Machine failure"].sum()
print("Toplam arıza sayısı:", total_failures)

# Arıza oranı #
failure_rate = df["Machine failure"].mean() * 100
print("Makine arıza oranı: %.2f%%" % failure_rate)

# Ürün tipine göre arızalar #
failures_by_type = df.groupby("Type")["Machine failure"].sum()
print("Ürün türüne göre arızalar:\n", failures_by_type)

# Korelasyon analizi #
corr = df.select_dtypes(include=['number']).corr()

print("Machine Failure ile korelasyon:")
print(corr["Machine failure"].sort_values(ascending=False)[1:])

# Korelasyon ısı haritası #
plt.figure(figsize=(10,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")

plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.show()

# Arızalı ve arızasız makinelerin ortalamaları #
failure_analysis = df.select_dtypes(include=['number']).groupby(df["Machine failure"]).mean()

print("Arızalı ve Arızasız Makine Karşılaştırması:")
print(failure_analysis)

# arıza sayısı grafiğidir ##
sns.countplot(x="Machine failure",data=df)
plt.title("machine failure count")
plt.show()

#ürün tipine göre arıza grafiğidir##
sns.countplot(x="Type", hue="Machine failure", data=df)
plt.title("Failures by Product Type")
plt.show()