import pandas as pd
import pyreadstat
import matplotlib.pyplot as plt
import seaborn as sns

import six_sigmas
import distribution_analyse
import hampel_test

df, meta = pyreadstat.read_sav('data.sav')
prepared_df, meta2 = pyreadstat.read_sav('prepared_data.sav')
sns.set_style('whitegrid')

print(df['k1'].shape)
print(prepared_df['k1_n'].shape)

df_filtered = six_sigmas.delete_outliers(df[1:-1])
print(df_filtered['k1'].shape)

df_filtered2 = six_sigmas.censoring_data(df[1:-1])
print(df_filtered2['k1'].shape)

sns.histplot(df, x='k1')
sns.histplot(prepared_df, x='k1', color='red')
plt.show()