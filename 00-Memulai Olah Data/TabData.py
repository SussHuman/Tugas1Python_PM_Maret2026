import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Installisasi import-an dlu dengan
# pip install matplotlib numpy pandas

Tab = pd.read_csv("00-Memulai Olah Data/Tab.csv")
print(Tab)
print("================================")
print("Tab untuk Negara")
print(Tab["Negara"])
print("================================")
print("Tab untuk Ibukota")
print(Tab.Ibukota)

print("================================")
print("Visual Grafik")
year = [1980, 1990, 2000, 2010, 2020]
price = [2.5, 7.6, 9.7, 15.8, 22.9]
plt.title("Visualisasi Grafik")
plt.plot(year, price)
plt.show()
# plt.scatter(year,price)
#plt.bar(year,price)
print("================================")