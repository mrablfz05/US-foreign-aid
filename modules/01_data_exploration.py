# %% [markdown]
# <h1 style="color: #ddf; text-align: center; font-size: 2.9em">Data Explority (Statistical Section)</h1>

# %%
import pandas as pd
from scipy.stats import skew

# %%
data_path = "../data/raw/us_foreign_aid_complete.csv"
us_foreign = pd.read_csv(data_path)
print(len(us_foreign))

# %%
print("US foreign columns: ", us_foreign.columns)

# %%
us_foreign.head(5)

# %%
print(us_foreign.isnull().sum())

# %%
us_foreign["Income Group ID"].describe()

# %%
us_foreign["Income Group ID"].head(10)

# %%
us_foreign["Income Group Name"].head(10)

# %%
us_foreign["Income Group Acronym"].head(10)

# %%
us_foreign["Income Group ID"].unique()

# %%
us_foreign["Income Group Name"].unique()

# %%
us_foreign["Income Group Acronym"].unique()

# %%
us_foreign["Country Code"].head()

# %%
us_foreign["Country Name"].head()

# %%
# Afghanistan country code
us_foreign["Country Code"][1500: 1505]

# %%
# Paraguay country code
us_foreign["Country Code"][2100000: 2100005]

# %%
us_foreign["Region Name"].unique()

# %%
us_foreign["Region ID"].unique()

# %%
us_foreign["Managing Agency Name"].unique()

# %%
us_foreign["Managing Agency ID"].unique()

# %%
us_foreign["Managing Agency Acronym"].unique()

# %%
us_foreign["Managing Sub-agency or Bureau Name"].unique()

# %%
us_foreign["Implementing Partner Category Name"].unique()

# %%
us_foreign["Implementing Partner Sub-category Name"].unique()

# %%
us_foreign["Funding Agency Acronym"].unique()

# %%
us_foreign["Activity Description"].head()

# %%
us_foreign["Activity Description"][7000: 7010]

# %%
us_foreign["Activity ID"].unique()

# %%
us_foreign["Activity Start Date"].head()

# %%
us_foreign["Activity End Date"].head()

# %%
us_foreign["Activity Start Date"].isnull().sum()

# %%
us_foreign["Activity End Date"].isnull().sum()

# %%
# Have some huge nulls so we can get all columns percentage to see in eye
null_percentage = us_foreign.isnull().sum() * 100 / len(us_foreign)
null_percentage_formatted = null_percentage.apply(lambda x: f"{x:.2f}%")
null_percentage_formatted

# %%
us_foreign["Activity Project Number"].head()

# %%
us_foreign["Activity Project Number"][80000: 80010]

# %%
us_foreign["Activity Project Number"].unique()

# %%
us_foreign["Transaction Date"].head()

# %%
# us_foreign["activity_budget_amount"][8500: 8520]
# activity_budget_amount column have around 80% of null so I just use non-null values to see data
activity_budget_amount_non_null = us_foreign[us_foreign["activity_budget_amount"].notnull()]
activity_budget_amount_non_null.head()

# %%
activity_budget_amount_non_null["activity_budget_amount"].describe()

# %%
# non-numerical values
mask_invalid = ~us_foreign["Fiscal Year"].astype(str).str.isnumeric()
print(us_foreign["Fiscal Year"][mask_invalid].unique())

# %%
# '1976tq' This is the value that prevented to convert data to int
us_foreign["Fiscal Year"].unique()

# %%
us_foreign = us_foreign[us_foreign["Fiscal Year"] != '1976tq']
us_foreign.head()

# %%
clean_dtype = us_foreign["Fiscal Year"]
fiscal_year_converted = us_foreign["Fiscal Year"].astype("int")
start_end_year = fiscal_year_converted < 2000
start_end_year

# %%
us_foreign["Fiscal Year"].unique()

# %%
us_foreign.shape

# %%
unique_info = us_foreign.nunique().sort_values(ascending=False)
print(unique_info)

# %%
print(us_foreign.dtypes)

# %%
print(us_foreign.describe().T)

# %%
important_cols = ["Current Dollar Amount", "Constant Dollar Amount", "Fiscal Year", "Transaction Date"]
print(us_foreign[important_cols].describe(include='all').T)

# %%
print("Skewness:\n", us_foreign.select_dtypes(include='number').skew().sort_values())
print("Kurtosis:\n", us_foreign.select_dtypes(include='number').kurtosis().sort_values())

# %%
# This column is about dataset correlation but I commented because the takes too much space
# print(us_foreign.corr(numeric_only=True).round(2))

# %%
cat_cols = us_foreign.select_dtypes(include='object').columns

for col in cat_cols:
    print(f"\n🟩 {col}")
    print(us_foreign[col].value_counts(dropna=False).head(10))


# %%
print(us_foreign.groupby("Fiscal Year")["Current Dollar Amount"].sum().sort_values(ascending=False).head(10))

# %% [markdown]
# <h1 style="color: #daf; text-align: center; font-size: 2.9em">Data Explority (Visiulazation Section)</h1>

# %%
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# %%
us_foreign["Country Name"].value_counts().head(10).plot(kind="barh")

# %%
us_foreign['Country Name'].value_counts().head(20).plot(kind='barh', figsize=(10,6), title='Top 20 Countries by Number of Records')
plt.xlabel('Number of Records')
plt.tight_layout()
plt.show()

# %%
country_total = us_foreign.groupby('Country Name')['Constant Dollar Amount'].sum().sort_values(ascending=False).head(30)
fig = px.bar(country_total, x=country_total.values, y=country_total.index,
    labels={'x':'Total Aid (USD)', 'y':'Country Name'},
    title='Top 30 Countries by Total US Aid')
fig.show()

# %%
yearly_total = us_foreign.groupby('Fiscal Year')['Constant Dollar Amount'].sum().reset_index()
fig = px.line(yearly_total, x='Fiscal Year', y='Constant Dollar Amount',
    markers=True, title='Total US Aid Over Time')
fig.show()

# %%
region_total = us_foreign.groupby('Region Name')['Constant Dollar Amount'].sum().reset_index()
fig = px.bar(region_total, x='Constant Dollar Amount', y='Region Name',
    title='Total US Aid by Region', orientation='h')
fig.show()

# %%
income_total = us_foreign.groupby('Income Group Name')['Constant Dollar Amount'].sum().reset_index()
fig = px.pie(income_total, names='Income Group Name', values='Constant Dollar Amount',
    title='Aid Distribution by Income Group')
fig.show()

# %%
agency_total = us_foreign.groupby('Managing Agency Name')['Constant Dollar Amount'].sum().sort_values(ascending=False).head(10)
fig = px.bar(agency_total, x=agency_total.values, y=agency_total.index,
    title='Top 10 Managing Agencies by Aid Amount', labels={'x': 'Total Aid (USD)'})
fig.show()

# %%
sector_total = us_foreign.groupby('International Sector Name')['Constant Dollar Amount'].sum().sort_values(ascending=False).head(15)
fig = px.bar(sector_total, x=sector_total.values, y=sector_total.index,
    title='Aid by International Sector', labels={'x': 'Total Aid (USD)'})
fig.show()

# %%
us_cat_total = us_foreign.groupby('US Category Name')['Constant Dollar Amount'].sum().sort_values(ascending=False).head(15)
fig = px.bar(us_cat_total, x=us_cat_total.values, y=us_cat_total.index,
    title='Aid by US Category', labels={'x': 'Total Aid (USD)'})
fig.show()

# %%
selected_countries = ['Iran', 'Afghanistan', 'Iraq']
plt.figure(figsize=(10, 6))

for country in selected_countries:
    yearly = us_foreign[us_foreign['Country Name'] == country].groupby('Fiscal Year')['Constant Dollar Amount'].sum()
    plt.plot(yearly.index, yearly.values, label=country)

plt.legend()
plt.title('Aid Trend for Selected Countries')
plt.xlabel('Year')
plt.ylabel('Aid (USD)')
plt.tight_layout()
plt.show()

# %%
plt.figure(figsize=(8,6))
sns.scatterplot(data=us_foreign, x='activity_budget_amount', y='Constant Dollar Amount', alpha=0.4)
plt.title('Budget vs Aid Amount')
plt.xlabel('Activity Budget Amount')
plt.ylabel('Actual Aid Amount')
plt.tight_layout()
plt.show()

# %%
country_total = us_foreign.groupby('Country Name')['Constant Dollar Amount'].sum().reset_index()
fig = px.choropleth(country_total, locations="Country Name", locationmode="country names",
    color="Constant Dollar Amount", hover_name="Country Name",
    title="US Aid by Country (Choropleth Map)")
fig.show()

# %%
numeric_cols = us_foreign.select_dtypes(include=['float64', 'int64'])
numeric_cols = numeric_cols.dropna(axis=1, how='all')
corr = numeric_cols.corr()

plt.figure(figsize=(25, 23))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.6, annot_kws={"size": 13})
plt.xticks(fontsize=17)
plt.yticks(fontsize=17)
plt.title('Correlation Matrix of Numeric Features')
plt.tight_layout()
plt.show()

# %%
plt.figure(figsize=(10,6))
sns.histplot(us_foreign['Current Dollar Amount'], bins=50, kde=True)
plt.title("Distribution of Current Dollar Amount", fontsize=16)
plt.xlabel("Amount (USD)")
plt.ylabel("Frequency")
plt.xscale('log')
plt.show()

# %%
region_totals = us_foreign.groupby('Region Name')['Current Dollar Amount'].sum().reset_index()

fig = px.pie(region_totals, 
    names='Region Name', 
    values='Current Dollar Amount', 
    title='Funding Distribution by Region')
fig.show()


# %%
trend = us_foreign.groupby('Fiscal Year')['Current Dollar Amount'].sum().reset_index()

fig = px.line(trend, 
    x='Fiscal Year', 
    y='Current Dollar Amount', 
    title='US Foreign Aid Over Time',
    markers=True)
fig.show()


# %%
agency_totals = us_foreign.groupby('Funding Agency Acronym')['Current Dollar Amount'].sum().nlargest(15).reset_index()

fig = px.bar(agency_totals, 
    x='Funding Agency Acronym', 
    y='Current Dollar Amount', 
    title='Top 15 Funding Agencies by Aid Amount',
    text_auto='.2s')
fig.show()

# %%
income_trend = us_foreign.groupby(['Fiscal Year','Income Group Name'])['Current Dollar Amount'].sum().reset_index()

fig = px.area(income_trend, 
    x='Fiscal Year', 
    y='Current Dollar Amount', 
    color='Income Group Name', 
    title='Aid Trend by Income Group')
fig.show()

# %%
fig = px.treemap(us_foreign, 
    path=['Region Name', 'Country Name'], 
    values='Current Dollar Amount', 
    title='Funding Treemap by Region & Country')
fig.show()

# %%

import pandas as pd
import plotly.express as px
# import os
# print("Saving HTML to:", os.getcwd())
# fig.write_html("D:/udemy/resources/projects/us_foreign_aid/plots/Top 5 Countries by US Foreign Aid (1946–2025, Every 2 Years).html")

df_countries = us_foreign[us_foreign['Country Name'].str.lower() != 'world'].dropna(subset=['Country Name', 'Fiscal Year'])
df_countries = df_countries[['Fiscal Year', 'Country Name', 'Current Dollar Amount']]
total_aid_per_country = df_countries.groupby('Country Name')['Current Dollar Amount'].sum().reset_index()
top_5_countries = total_aid_per_country.sort_values('Current Dollar Amount', ascending=False).head(5)['Country Name'].tolist()

df_countries = df_countries[df_countries['Country Name'].isin(top_5_countries)]
df_countries['Fiscal Year'] = pd.to_numeric(df_countries['Fiscal Year'], errors='coerce')
df_countries = df_countries.dropna(subset=['Fiscal Year'])
df_countries['Fiscal Year'] = df_countries['Fiscal Year'].astype(int)
df_countries = df_countries[df_countries['Fiscal Year'].between(1946, 2025)]
df_countries = df_countries[df_countries['Fiscal Year'] % 2 == 0]
df_grouped = df_countries.groupby(['Fiscal Year', 'Country Name'])['Current Dollar Amount'].sum().reset_index()
df_grouped['Aid (Billion USD)'] = df_grouped['Current Dollar Amount'] / 1e9

fig = px.bar(
    df_grouped,
    x='Aid (Billion USD)',
    y='Country Name',
    color='Country Name',
    orientation='h',
    animation_frame='Fiscal Year',
    title='Top 5 Countries by US Foreign Aid (1946–2025, Every 2 Years)',
    range_x=[0, df_grouped['Aid (Billion USD)'].max()],
    height=700,
    category_orders={'Fiscal Year': sorted(df_grouped['Fiscal Year'].unique())}
)

fig.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 700
fig.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 2000

fig.show()


# %%
import os
# print("Saving HTML to:", os.getcwd())
# fig.write_html("D:/udemy/resources/projects/us_foreign_aid/plots/Top Regions by US Foreign Aid (1946–2025, Every 2 Years).html")


df_regions = us_foreign[
    (us_foreign['Country Name'].str.lower() != 'world') &
    us_foreign['Region Name'].notna()
].dropna(subset=['Fiscal Year', 'Region Name'])

df_regions = df_regions[['Fiscal Year', 'Region Name', 'Current Dollar Amount']]
df_regions['Fiscal Year'] = pd.to_numeric(df_regions['Fiscal Year'], errors='coerce')
df_regions = df_regions.dropna(subset=['Fiscal Year'])
df_regions['Fiscal Year'] = df_regions['Fiscal Year'].astype(int)
df_regions = df_regions[df_regions['Fiscal Year'].between(1946, 2025)]

df_grouped_region = df_regions.groupby(['Fiscal Year', 'Region Name'])['Current Dollar Amount'].sum().reset_index()
df_top_region = df_grouped_region.sort_values(['Fiscal Year', 'Current Dollar Amount'], ascending=[True, False]) \
    .groupby('Fiscal Year').head(20)

df_top_region['Aid (Billion USD)'] = df_top_region['Current Dollar Amount'] / 1e9

fig = px.bar(
    df_top_region,
    x='Aid (Billion USD)',
    y='Region Name',
    color='Region Name',
    orientation='h',
    animation_frame='Fiscal Year',
    title='Top Regions by US Foreign Aid (1946–2025, Every 2 Years)',
    range_x=[0, df_top_region['Aid (Billion USD)'].max()],
    height=700,
    category_orders={'Fiscal Year': sorted(df_top_region['Fiscal Year'].unique())}
)

fig.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 700
fig.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 2000

fig.show()

# %%
us_foreign["International Category Name"].unique()

# %%

# import os
# print("Saving HTML to:", os.getcwd())
# fig.write_html("D:/udemy/resources/projects/us_foreign_aid/plots/US Foreign Aid (Excluding Other) (1946–2025, Every 2 Years).html")

classification_col = 'International Category Name'

df_class = us_foreign[
    (us_foreign['Country Name'].str.lower() != 'world') &
    us_foreign[classification_col].notna()
].dropna(subset=['Fiscal Year', classification_col])

df_class = df_class[~df_class[classification_col].str.strip().str.lower().eq('other')]
df_class = df_class[['Fiscal Year', classification_col, 'Current Dollar Amount']]

df_class['Fiscal Year'] = pd.to_numeric(df_class['Fiscal Year'], errors='coerce')
df_class = df_class.dropna(subset=['Fiscal Year'])
df_class['Fiscal Year'] = df_class['Fiscal Year'].astype(int)

df_class = df_class[df_class['Fiscal Year'].between(1946, 2025)]
df_class = df_class[df_class['Fiscal Year'] % 2 == 0]

df_grouped_class = df_class.groupby(['Fiscal Year', classification_col])['Current Dollar Amount'].sum().reset_index()
df_grouped_class['Aid (Billion USD)'] = df_grouped_class['Current Dollar Amount'] / 1e9

fig = px.bar(
    df_grouped_class,
    x='Aid (Billion USD)',
    y=classification_col,
    color=classification_col,
    orientation='h',
    animation_frame='Fiscal Year',
    title=f'US Foreign Aid by {classification_col} (Excluding "Other") (1946–2025, Every 2 Years)',
    range_x=[0, df_grouped_class['Aid (Billion USD)'].max()],
    height=700,
    category_orders={'Fiscal Year': sorted(df_grouped_class['Fiscal Year'].unique())}
)

fig.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 700
fig.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 2000
fig.show()

# %%
df = us_foreign[
    (us_foreign['Country Name'].str.lower() != 'world') &
    us_foreign['Fiscal Year'].notna() &
    us_foreign['Current Dollar Amount'].notna()
]

df['Fiscal Year'] = pd.to_numeric(df['Fiscal Year'], errors='coerce')
df = df.dropna(subset=['Fiscal Year'])
df['Fiscal Year'] = df['Fiscal Year'].astype(int)

df_grouped = df.groupby(['Fiscal Year', 'Country Name'])['Current Dollar Amount'].sum().reset_index()

df_grouped['Aid Magnitude'] = df_grouped['Current Dollar Amount'].abs()

df_grouped['Aid Type'] = df_grouped['Current Dollar Amount'].apply(
    lambda x: 'Aid Given' if x > 0 else 'Funds Returned'
)

fig = px.scatter(
    df_grouped,
    x="Fiscal Year",
    y="Current Dollar Amount",
    color="Aid Type",
    size="Aid Magnitude",
    hover_name="Country Name",
    title="US Foreign Aid Over Time by Country",
    labels={
        "Current Dollar Amount": "Aid Amount (USD)",
        "Fiscal Year": "Year"
    },
    height=700
)

fig.update_layout(
    xaxis=dict(dtick=2),
    hovermode="closest"
)

fig.show()

# %%
df_region = df.groupby(['Region Name', 'Fiscal Year'])['Current Dollar Amount'].sum().reset_index()

df_region['Aid Magnitude'] = df_region['Current Dollar Amount'].abs()

fig = px.scatter(
    df_region,
    x="Fiscal Year",
    y="Current Dollar Amount",
    color="Region Name",
    size="Aid Magnitude",
    title="Aid by Region Over Time",
    height=700
)
fig.show()


# %%
df_cat = df.groupby(['International Category Name', 'Fiscal Year']).agg({
    'Current Dollar Amount': 'sum',
    'Activity ID': 'nunique'
}).reset_index()

df_cat['Current Dollar Amount (B)'] = df_cat['Current Dollar Amount'] / 1e9

fig = px.scatter(
    df_cat,
    x="Fiscal Year", y="Current Dollar Amount (B)",
    size="Activity ID", color="International Category Name",
    hover_name="International Category Name",
    title="Aid Categories Over Time",
    height=700
)
fig.show()


# %% [markdown]
# <h1 style="color: #ffc; text-align: center; font-size: 3em">***Done Data Explority***</h1>

# %%
import pickle

with open('D:/udemy/resources/projects/us_foreign_aid/data/processed/us_foreign.pkl', 'wb') as f:
    pickle.dump(us_foreign, f)

# %%



