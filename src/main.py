import pandas as pd
import pyreadstat
import matplotlib.pyplot as plt
import seaborn as sns

import ee_algorithm

df, meta = pyreadstat.read_sav('data.sav')
df_prepared, meta2 = pyreadstat.read_sav('prepared_data.sav')
df = df.drop('k4_new', axis=1)

selected_columns = df.columns[1:-1]
prepared_selected_columns = df_prepared.columns[-15:]

df_clean = ee_algorithm.prepare_data(df, selected_columns)

print(len(df), len(df_prepared), len(df_clean))
sns.histplot(df_clean, x='k18', color='green')
#sns.histplot(df_prepared, x='k1', color='red')
plt.show()