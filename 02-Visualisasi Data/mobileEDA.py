import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# install seaborn dulu dengan //pip install seaborn
import seaborn as sns

path='https://s3-api.us-geo.objectstorage.softlayer.net/cf-courses-data/CognitiveClass/DA0101EN/automobileEDA.csv'
df = pd.read_csv(path)
print(df.head())
print("================================")

# tipe data
print(df.dtypes)
print("================================")

#utk show
sns.regplot(x="engine-size", y="price", data=df)
plt.ylim(0,)
print("================================")

#  korelasi highway-mpg dan price
print(df[['highway-mpg', 'price']].corr())
sns.regplot(x="peak-rpm", y="price", data=df)
print("================================")

#  korelasi peak-rpm dan price
print(df[['peak-rpm','price']].corr())
print("================================")

print(df.describe())
print("================================")
#temasuk objek
print(df.describe(include=['object']))
print("================================")
#drive counts
print(df['drive-wheels'].value_counts())
print("================================")
# konversi ke frame
print(df['drive-wheels'].value_counts().to_frame())
drive_wheels_counts = df['drive-wheels'].value_counts().to_frame()
drive_wheels_counts.rename(columns={'drive-wheels': 'value_counts'}, inplace=True)
drive_wheels_counts
drive_wheels_counts.index.name = 'drive-wheels'
drive_wheels_counts
print("================================")

#engine loc
engine_loc_counts = df['engine-location'].value_counts().to_frame()
engine_loc_counts.rename(columns={'engine-location': 'value_counts'}, inplace=True)
engine_loc_counts.index.name = 'engine-location'
engine_loc_counts.head(10)

#data series
print(df['drive-wheels'].unique())
print("================================")

#new frame
df_group_one = df[['drive-wheels','body-style','price']]
# grouping
df_group_one = df_group_one.groupby(['drive-wheels'],as_index=False).mean()
df_group_one
print("================================")

# grouping 2
df_gptest = df[['drive-wheels','body-style','price']]
grouped_test1 = df_gptest.groupby(['drive-wheels','body-style'],as_index=False).mean()
grouped_test1
print("================================")

# Pivot
grouped_pivot = grouped_test1.pivot(index='drive-wheels',columns='body-style')
grouped_pivot
print("================================")
# NaN == 0
grouped_pivot = grouped_pivot.fillna(0) #fill missing values with 0
grouped_pivot
print("================================")

#fungsi group-by
df_gptest2 = df[['body-style','price']]
grouped_test_bodystyle = df_gptest2.groupby(['body-style'],as_index= False).mean()
grouped_test_bodystyle
print("================================")

#visualisasi heatmap
plt.pcolor(grouped_pivot, cmap='RdBu')
plt.colorbar()
plt.show()

fig, ax = plt.subplots()
im = ax.pcolor(grouped_pivot, cmap='RdBu')

# nama label
row_labels = grouped_pivot.columns.levels[1]
col_labels = grouped_pivot.index

# pindahkan ticks and labels ke tenah
ax.set_xticks(np.arange(grouped_pivot.shape[1]) + 0.5, minor=False)
ax.set_yticks(np.arange(grouped_pivot.shape[0]) + 0.5, minor=False)

# masukan  labels
ax.set_xticklabels(row_labels, minor=False)
ax.set_yticklabels(col_labels, minor=False)

# rotasi label
plt.xticks(rotation=90)

fig.colorbar(im)
plt.show()

#groupby 2
grouped_test2=df_gptest[['drive-wheels', 'price']].groupby(['drive-wheels'])
grouped_test2.head(2)
# show data
df_gptest

# ANOVA
f_val, p_val = stats.f_oneway(grouped_test2.get_group('fwd')['price'], grouped_test2.get_group('rwd')['price'], grouped_test2.get_group('4wd')['price'])  
print( "ANOVA results: F=", f_val, ", P =", p_val)   

# menampilkan f-score dan p-value'
f_val, p_val = stats.f_oneway(grouped_test2.get_group('fwd')['price'], grouped_test2.get_group('rwd')['price'])  
print( "ANOVA results: F=", f_val, ", P =", p_val )

# menampilkan f-score dan p-value
f_val, p_val = stats.f_oneway(grouped_test2.get_group('4wd')['price'], grouped_test2.get_group('fwd')['price'])  
print("ANOVA results: F=", f_val, ", P =", p_val)
