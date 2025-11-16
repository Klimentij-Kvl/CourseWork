import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def filter_six_sigma_rule(df_column: pd.Series)->pd.Series:
    mu = df_column.mean()
    sigma = df_column.std()
    lower_bound = mu - 6 * sigma
    upper_bound = mu + 6 * sigma
    filtered_column = df_column[(df_column >= lower_bound) & (df_column <= upper_bound)]
    return filtered_column

def filter_extreme_observations(df: pd.DataFrame):
    df_filtered = df.copy()
    for col in df_filtered[1:-1].columns:
        df_filtered[col] = filter_six_sigma_rule(df[col])
    return df_filtered

def test(df: pd.DataFrame):
    df_filtered = filter_extreme_observations(df)

    fig, axes = plt.subplots(1, 2, figsize=(10,4))
    sns.boxplot(y=df['k1'], ax=axes[0], color='lightcoral')
    axes[0].set_title("До очистки (включая выбросы)")
    sns.boxplot(y=df_filtered['k1'], ax=axes[1], color='lightgreen')
    axes[1].set_title("После очистки по правилу 6-сигма")
    plt.tight_layout()

    print(df.shape, df_filtered.shape)
    plt.show()

"""
df, meta = pyreadstat.read_sav('data.sav')
sns.set_style('whitegrid')
df_filtered = filter_extreme_observations(df)

fig, axes = plt.subplots(1, 2, figsize=(10,4))

sns.boxplot(y=df['k9'], ax=axes[0], color='lightcoral')
axes[0].set_title("До очистки (включая выбросы)")

sns.boxplot(y=df_filtered['k9'], ax=axes[1], color='lightgreen')
axes[1].set_title("После очистки по правилу 6-сигма")

plt.tight_layout()

print("размер данных:", df.shape, df_filtered.shape)
plt.show()
"""