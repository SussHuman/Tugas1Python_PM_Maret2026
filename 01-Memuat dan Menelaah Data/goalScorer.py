import pandas as pd
import numpy as np

path = "01-Memuat dan Menelaah Data/epl-goalscorer(20-21).csv"
df = pd.read_csv(path)
print(df.head())
print("================================")
print(df.tail())
print("================================")
print("Data types")
print(df.dtypes)
print("================================")


df_noid = df.iloc[:,2:]
print(df_noid)
print("================================")
print(df_noid.describe())
print("================================")
print(df_noid.describe(include="all"))
print("================================")

#Fungsi untik tiap kolom 
# biasa memakai df_noid.mean() untuk menemukan rata rata
rata_rata = df_noid.mean(numeric_only=True)
print(rata_rata)
print("================================")
# df_noid.sum() untuk menghitung total
total = df_noid.sum(numeric_only=True)
print(total)
print("================================")
#df_noid.median(), mencari nilai tengah
nilai_tengah = df_noid.median(numeric_only=True)
print(nilai_tengah)
print("================================")
#df_noid.var(), mencari varian
varians = df_noid.var(numeric_only=True)
print(varians)
print("================================")
#df_noid.std(), standar deviasi
standar_deviasi = df_noid.std(numeric_only=True)
print(standar_deviasi)
print("================================")
#df_noid.quantile(0.75)
q3 = df_noid.quantile(0.75, numeric_only=True)
print(q3)
print("================================")


# Mencari korelasi antar kolom
korelasi = df_noid.loc[:, 'games':].corr(numeric_only=True)
print(korelasi)