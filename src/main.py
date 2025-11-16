import pandas as pd
import pyreadstat
import matplotlib.pyplot as plt
import seaborn as sns

import six_sigmas
import distribution_analyse
import hampel_test

df, meta = pyreadstat.read_sav('data.sav')
sns.set_style('whitegrid')

#six_sigmas.test(df)

#hampel_test.test(df)
#print(hampel_test.filter_hampel_test(df['k9']))
print(df)
sns.histplot(data=df, x='k4')
plt.show()