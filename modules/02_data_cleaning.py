# %% [markdown]
# <h1 style="color: #ddf; text-align: center; font-size: 2.9em">Data Cleaning</h1>

# %%
import pandas as pd
import numpy as np

# %%
us_foreign = pd.read_parquet("../data/processed/us_foreign_clean.parquet")

# %%
print(us_foreign.columns.tolist())

# %%
df_countries = us_foreign[['Country Code', 'Country Name']].drop_duplicates().reset_index(drop=True)
df_countries.head()

# %%
us_foreign = us_foreign.drop(columns=["Country Name"])
us_foreign.head(1)

# %%
us_foreign["Income Group Name"].unique() #Low Income Country, Upper Middle Income Country and ...
us_foreign = us_foreign.drop(columns=["Income Group Name"])
us_foreign.head(1)


# %%
df_managing_agency_name = us_foreign[['Managing Agency Name']].drop_duplicates().reset_index(drop=True)
df_managing_agency_name.head()

# %%
us_foreign = us_foreign.drop(columns=["Managing Agency Name"])
us_foreign.head(2)

# %%
# If you have memory problem, you can use this to freeup dataframe and run again
# notice: do not uncomment this block while running all cells because it drops data from ram
# del us_foreign
# import gc
# gc.collect()

# %%
df_managing_sub_agency_bureau_name = us_foreign[['Managing Sub-agency or Bureau Name']].drop_duplicates().reset_index(drop=True)
df_managing_sub_agency_bureau_name.head(2)

# %%
us_foreign = us_foreign.drop(columns=["Managing Sub-agency or Bureau Name"])
us_foreign.head(5)

# %%
us_foreign = us_foreign.dropna(subset=["Implementing Partner Category ID"])

# %%
us_foreign = us_foreign.drop(columns=["Implementing Partner Sub-category ID", "Implementing Partner Sub-category Name"])

# %%
us_foreign = us_foreign.drop(columns=["Funding Agency Name"])

# %%
us_foreign = us_foreign.drop(columns=["Activity ID", "Activity Name"])

# %%
us_foreign = us_foreign.drop(columns=["Activity Description"])

# %%
us_foreign = us_foreign.drop(columns=["Activity Project Number"])
us_foreign.head(5)

# %%
print(us_foreign.columns.tolist())

# %%
# I converted all dtypes from 64 fromat to better one to handle memory error(ofcourse in my local machine and maby your machine is better that main).

# Country ID int64 => int16 \ min => 4, max => 1072
# Country Code object => ...
# Region ID int64 => int8 \ min => 1, max => 7
# Region Name object => ...
# Income Group ID float64 => float16 \ min => 1.0, max => 4.0
# Managing Agency ID int64 => int8 \ min => 1, max => 99
# Managing Sub-agency or Bureau ID int64 => int16 \ min => 1, max => 999
# Implementing Partner Category ID float64 => float16 \ min => 1.0, max => 8.0
# Implementing Partner ID int64 => int32 \ min => 1,000,000, max => 4,000,000
# International Category ID int64 => int8 \ min => 1, ma => 8
# International Sector Code int64 => int16 \ min => 111, max => 998
# International Purpose Code int64 => \ min => 11,000, max => 1,520,000
# US Category ID int64 => int8 \ min => 1, max => 9
# US Sector ID int64 => int8 \ min => 1, max => 52
# Funding Agency ID int64 => int8 \ min => 1, max => 99
# Foreign Assistance Objective ID int64 => int8 \ min => 1, max => 2
# Aid Type Group ID int64 => int8 \ min => 1, max => 7
# Submission ID int64 => int16 \ min => 1, max => 999
# Transaction Type ID int64 => int8 \ min => 2, max => 3
# I checked out Current Doller Amount and Constant Doller Amount that had huge range of numbers so I put it be default dtype(int64)
# aid_type_id int64 => int8 \ min => 1, max => 24
# I checked out activity_budget_amount that had huge range of numbers so I put it be default dtype(float64)
# submission_activity_id int64 => int32 \ min => 1, max => 76,000


# %%
print(us_foreign.dtypes)

# %%
def optimize_dtypes(df):
    us_foreign['Country ID'] = us_foreign['Country ID'].astype(np.int16)
    us_foreign['Region ID'] = us_foreign['Region ID'].astype(np.int8)
    us_foreign['Income Group ID'] = us_foreign['Income Group ID'].astype(np.float16)
    us_foreign['Managing Agency ID'] = us_foreign['Managing Agency ID'].astype(np.int8)
    us_foreign['Managing Sub-agency or Bureau ID'] = us_foreign['Managing Sub-agency or Bureau ID'].astype(np.int16)
    us_foreign['Implementing Partner Category ID'] = us_foreign['Implementing Partner Category ID'].astype(np.float16)
    us_foreign['Implementing Partner ID'] = us_foreign['Implementing Partner ID'].astype(np.int32)
    us_foreign['International Category ID'] = us_foreign['International Category ID'].astype(np.int8)
    us_foreign['International Sector Code'] = us_foreign['International Sector Code'].astype(np.int16)
    us_foreign['International Purpose Code'] = us_foreign['International Purpose Code'].astype(np.int32)
    us_foreign['US Category ID'] = us_foreign['US Category ID'].astype(np.int8)
    us_foreign['US Sector ID'] = us_foreign['US Sector ID'].astype(np.int8)
    us_foreign['Funding Agency ID'] = us_foreign['Funding Agency ID'].astype(np.int8)
    us_foreign['Foreign Assistance Objective ID'] = us_foreign['Foreign Assistance Objective ID'].astype(np.int8)
    us_foreign['Aid Type Group ID'] = us_foreign['Aid Type Group ID'].astype(np.int8)
    us_foreign['Submission ID'] = us_foreign['Submission ID'].astype(np.int16)
    us_foreign['Transaction Type ID'] = us_foreign['Transaction Type ID'].astype(np.int8)
    us_foreign['aid_type_id'] = us_foreign['aid_type_id'].astype(np.int8)
    us_foreign['submission_activity_id'] = us_foreign['submission_activity_id'].astype(np.int32)

    return df

us_foreign = optimize_dtypes(us_foreign)

print(us_foreign.dtypes)


# %%
# Have some huge nulls so we can get all columns percentage to see in eye
null_percentage = us_foreign.isnull().sum() * 100 / len(us_foreign)
null_percentage_formatted = null_percentage.apply(lambda x: f"{x:.2f}%")
null_percentage_formatted

# %% [markdown]
# <h1 style="fontsize=""">Strategy for filling null values</h1>

# %%
# --------------------------------------------------------------
# Missing Value Imputation Strategy (3-Phase Approach)
# --------------------------------------------------------------
# Goal:
# Fill missing values (Null / NaN) in a large dataset step-by-step,
# maximizing accuracy while avoiding memory overload issues.
#
# PHASE 1: Low Null Columns (<5% missing)
# - For columns with a very small proportion of missing values.
# - Use a Mapping approach:
#     1) Identify a key column that has a stable one-to-one or many-to-one relationship 
#        with the target column.
#     2) Build a mapping dictionary from complete rows (key → value).
#     3) Use .map() to fill missing values based on the key.
# - Advantage: Fast, precise, no significant extra memory usage.
#
# PHASE 2: Mid Null Columns (~5%–40% missing)
# - For columns with enough non-missing data but without a simple direct mapping.
# - Use a lightweight machine learning model such as LightGBM:
#     1) Split data into training set (no null) and prediction set (nulls).
#     2) Encode categorical features (Label Encoding or similar).
#     3) Train the LightGBM model to predict the target column.
#     4) Fill missing values with model predictions.
# - Advantage: Can capture complex patterns between columns.
#
# PHASE 3: High Null Columns (>40% missing)
# - For columns with large amounts of missing data.
# - Direct predictive modeling is risky due to limited real samples.
# - Options:
#     a) Use advanced models with careful feature selection (LightGBM/XGBoost/CatBoost)
#        and cross-validation to avoid overfitting.
#     b) Use domain knowledge or external data sources to guide imputation.
#     c) In some cases, drop the column if it has too little usable information.
#
# Notes:
# - Always start from columns with the lowest null percentages and move toward the highest.
#   Each imputation step increases the amount of complete data for the next phase.
# - Keep an eye on memory usage with large datasets — process column-by-column if needed.
# - Validate imputations where possible (statistical checks, domain expert review).
# --------------------------------------------------------------


# %%
country_code_map = (
    us_foreign.dropna(subset=["Country Code"])
    .drop_duplicates("Country ID")
    .set_index("Country ID")["Country Code"]
    .to_dict()
)

us_foreign["Country Code"] = us_foreign["Country Code"].fillna(
    us_foreign["Country ID"].map(country_code_map)
)


# %%
managing_agency_map = (
    us_foreign.dropna(subset=["Managing Agency Acronym"])
    .drop_duplicates("Managing Agency ID")
    .set_index("Managing Agency ID")["Managing Agency Acronym"]
    .to_dict()
)

us_foreign["Managing Agency Acronym"] = us_foreign["Managing Agency Acronym"].fillna(
    us_foreign["Managing Agency ID"].map(managing_agency_map)
)


# %%
funding_agency_map = (
    us_foreign.dropna(subset=["Funding Agency Acronym"])
    .drop_duplicates("Funding Agency ID")
    .set_index("Funding Agency ID")["Funding Agency Acronym"]
    .to_dict()
)

us_foreign["Funding Agency Acronym"] = us_foreign["Funding Agency Acronym"].fillna(
    us_foreign["Funding Agency ID"].map(funding_agency_map)
)

# %%
us_foreign["Fiscal Year"] = pd.to_numeric(us_foreign["Fiscal Year"], errors="coerce").astype("Int64")

# %%
# -----------------------------
# Step: Mid/High Null Imputation using LightGBM
# -----------------------------

# %%
import re, gc, warnings
from lightgbm import LGBMClassifier, LGBMRegressor
from tqdm import tqdm

warnings.filterwarnings("ignore")
RNG = 42

GBM_CLS_KW = dict(
    n_estimators=200,
    learning_rate=0.05,
    num_leaves=31,
    min_data_in_leaf=200,
    subsample=0.9,
    colsample_bytree=0.9,
    n_jobs=-1,
    random_state=RNG
)
GBM_REG_KW = dict(
    n_estimators=300,
    learning_rate=0.05,
    num_leaves=31,
    min_data_in_leaf=200,
    subsample=0.9,
    colsample_bytree=0.9,
    n_jobs=-1,
    random_state=RNG
)

MISSING_RATE_MODEL_THRESHOLD = 0.01
MAX_TRAIN_ROWS = 1_000_000

# %%
MEANINGFUL_REGEX = re.compile(r'(?i)(name|acronym|code|id|date)')

all_cols = us_foreign.columns.tolist()
meaningful_cols = [c for c in all_cols if MEANINGFUL_REGEX.search(c)]
meaningful_backup = us_foreign[meaningful_cols].copy()

for c in us_foreign.columns:
    dt = us_foreign[c].dtype
    if dt == 'object':
        us_foreign[c] = us_foreign[c].astype('category')
    elif pd.api.types.is_float_dtype(dt):
        us_foreign[c] = us_foreign[c].astype('float32')
    elif pd.api.types.is_integer_dtype(dt) and us_foreign[c].isna().any():
        us_foreign[c] = us_foreign[c].astype('float32')
gc.collect()

# %%
encoders = {}

def encode_categorical_inplace(df: pd.DataFrame, col: str):
    s = df[col]
    if not pd.api.types.is_categorical_dtype(s):
        s = s.astype('category')
    cats = s.cat.categories
    code_to_label = dict(enumerate(cats.tolist()))
    label_to_code = {v: k for k, v in code_to_label.items()}
    encoders[col] = {'code_to_label': code_to_label, 'label_to_code': label_to_code}
    codes = s.cat.codes.astype('float32')
    codes = codes.mask(codes < 0, np.nan)
    df[col] = codes

for col in us_foreign.columns:
    if pd.api.types.is_categorical_dtype(us_foreign[col]):
        encode_categorical_inplace(us_foreign, col)

gc.collect()

# %%
missing_mask = us_foreign.isna()
target_cols = [c for c in all_cols if missing_mask[c].any() and missing_mask[c].mean() < 1.0]


# %%
orig_dtypes = us_foreign.dtypes.to_dict()

def _is_original_categorical(col):
    dt = orig_dtypes.get(col)
    return dt == 'object' or pd.api.types.is_categorical_dtype(dt)

def _pick_features(df: pd.DataFrame, target_col: str):
    feats = df.columns.drop(target_col).tolist()
    return feats

def _downsample_idx(mask, max_rows):
    idx = np.where(mask)[0]
    if len(idx) <= max_rows:
        return mask
    np.random.seed(RNG)
    keep_idx = np.random.choice(idx, max_rows, replace=False)
    new_mask = np.zeros_like(mask, dtype=bool)
    new_mask[keep_idx] = True
    return new_mask

# %%
def impute_column_with_gbm(df: pd.DataFrame, col: str):
    is_cat_target = _is_original_categorical(col)
    feats = _pick_features(df, col)

    y = df[col]
    train_idx = y.notna().values
    test_idx = ~train_idx

    if test_idx.sum() == 0:
        return 0

    if test_idx.mean() <= MISSING_RATE_MODEL_THRESHOLD:
        if is_cat_target:
            df.loc[test_idx, col] = y[train_idx].mode()[0]
        else:
            df.loc[test_idx, col] = y[train_idx].median()
        return test_idx.sum()

    X = df[feats]
    X_train = X[train_idx]
    X_test  = X[test_idx]
    y_train = y[train_idx]

    if X_train.shape[0] > MAX_TRAIN_ROWS:
        keep_mask = _downsample_idx(train_idx, MAX_TRAIN_ROWS)
        X_train = df.loc[keep_mask, feats]
        y_train = df.loc[keep_mask, col]

    model = LGBMClassifier(**GBM_CLS_KW) if is_cat_target else LGBMRegressor(**GBM_REG_KW)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    df.loc[test_idx, col] = preds
    df[col + "__imputed"] = False
    df.loc[test_idx, col + "__imputed"] = True

    del X_train, X_test
    gc.collect()
    return test_idx.sum()

# %%
imputed_counts = {}
for col in tqdm(target_cols, desc="Imputing columns"):
    imputed_counts[col] = impute_column_with_gbm(us_foreign, col)

gc.collect()


# %%
for col in meaningful_cols:
    if col in meaningful_backup.columns:
        mask = meaningful_backup[col].notna()
        us_foreign.loc[mask, col] = meaningful_backup.loc[mask, col]

if "Country Code" in meaningful_backup.columns:
    mask = meaningful_backup["Country Code"].notna()
    us_foreign.loc[mask, "Country Code"] = meaningful_backup.loc[mask, "Country Code"]

if "Income Group ID" in us_foreign.columns and "Income Group Acronym" in us_foreign.columns:
    mapping_df = meaningful_backup[["Income Group ID", "Income Group Acronym"]].drop_duplicates()
    mapping = dict(zip(mapping_df["Income Group ID"], mapping_df["Income Group Acronym"]))
    us_foreign["Income Group Acronym"] = us_foreign["Income Group ID"].map(mapping).fillna(us_foreign["Income Group Acronym"])

if "Managing Sub-agency or Bureau ID" in us_foreign.columns and "Managing Sub-agency or Bureau Acronym" in us_foreign.columns:
    mapping_df = meaningful_backup[["Managing Sub-agency or Bureau ID", "Managing Sub-agency or Bureau Acronym"]].drop_duplicates()
    mapping = dict(zip(mapping_df["Managing Sub-agency or Bureau ID"], mapping_df["Managing Sub-agency or Bureau Acronym"]))
    us_foreign["Managing Sub-agency or Bureau Acronym"] = us_foreign["Managing Sub-agency or Bureau ID"].map(mapping).fillna(us_foreign["Managing Sub-agency or Bureau Acronym"])

date_cols = ["Activity Start Date", "Activity End Date", "Transaction Date"]
for col in date_cols:
    if col in meaningful_backup.columns:
        mask = meaningful_backup[col].notna()
        us_foreign.loc[mask, col] = meaningful_backup.loc[mask, col]

imputed_cols = [c for c in us_foreign.columns if "__imputed" in c]
us_foreign.drop(columns=imputed_cols, inplace=True, errors="ignore")

gc.collect()
print("✅ Final cleanup done!")


# %%
for col in ["Activity Start Date", "Activity End Date"]:
    if col in us_foreign.columns:
        us_foreign[col] = pd.to_datetime(us_foreign[col], errors='coerce').dt.date

print("✅ ready format: (YYYY-MM-DD).")



# %%
# Check if model based gbm for filling nulls works or not
null_percentage = us_foreign.isnull().sum() * 100 / len(us_foreign)
null_percentage_formatted = null_percentage.apply(lambda x: f"{x:.2f}%")
null_percentage_formatted

# %%
print("🔎 Dataset validation checks...\n")

expected_cols = [
    "Country ID", "Country Code", "Region ID", "Region Name",
    "Income Group ID", "Income Group Acronym",
    "Managing Agency ID", "Managing Agency Acronym",
    "Managing Sub-agency or Bureau ID", "Managing Sub-agency or Bureau Acronym",
    "Activity Start Date", "Activity End Date", "Transaction Date"
]
missing_cols = [c for c in expected_cols if c not in us_foreign.columns]
if missing_cols:
    print(f"❌ Missing columns: {missing_cols}")
else:
    print("✅ All expected columns are present.")

id_cols = [c for c in us_foreign.columns if "ID" in c]
for col in id_cols:
    if pd.api.types.is_numeric_dtype(us_foreign[col]):
        print(f"✅ {col} is numeric.")
    else:
        print(f"⚠️ {col} is NOT numeric (dtype={us_foreign[col].dtype}).")

acr_cols = [c for c in us_foreign.columns if "Acronym" in c]
for col in acr_cols:
    sample = us_foreign[col].dropna().astype(str).head(5).tolist()
    print(f"🔹 {col} sample values:", sample)
    if us_foreign[col].dtype in ["object", "category"]:
        print(f"✅ {col} looks categorical.")
    else:
        print(f"⚠️ {col} may not be categorical (dtype={us_foreign[col].dtype}).")

date_cols = ["Activity Start Date", "Activity End Date", "Transaction Date"]
for col in date_cols:
    if col in us_foreign.columns:
        try:
            pd.to_datetime(us_foreign[col].dropna().sample(5), errors="raise")
            print(f"✅ {col} contains valid date strings.")
        except Exception as e:
            print(f"⚠️ {col} may have invalid values:", str(e))

imputed_cols_left = [c for c in us_foreign.columns if "__imputed" in c]
if imputed_cols_left:
    print("❌ __imputed columns still present:", imputed_cols_left)
else:
    print("✅ No __imputed columns remain.")

null_rate = us_foreign.isna().mean().sort_values(ascending=False).head(10)
print("\n📊 Top 10 columns with most missing values:")
print(null_rate)

print("\n✅ Validation finished.")


# %%
us_foreign.head()

# %%
us_foreign["Country Code"] = us_foreign["Country Code"].astype(str).str.replace(r'[^A-Za-z]', '', regex=True)
us_foreign = us_foreign[us_foreign["Country Code"] != ""].copy()

# %%
print(us_foreign["Country ID"].apply(lambda x: isinstance(x, int)).all())

# %%
print(us_foreign[["Activity Start Date", "Activity End Date"]].dtypes)

# %%
print(us_foreign[["Activity Start Date", "Activity End Date"]].isna().sum())

# %%
us_foreign["Activity Start Date"] = pd.to_datetime(us_foreign["Activity Start Date"], errors="coerce")
us_foreign["Activity End Date"] = pd.to_datetime(us_foreign["Activity End Date"], errors="coerce")

start_year = 1946
end_year = 2025

out_of_range_start = us_foreign[(us_foreign["Activity Start Date"].dt.year < start_year) |
    (us_foreign["Activity Start Date"].dt.year > end_year)]
out_of_range_end = us_foreign[(us_foreign["Activity End Date"].dt.year < start_year) |
    (us_foreign["Activity End Date"].dt.year > end_year)]

wrong_order = us_foreign[us_foreign["Activity Start Date"] > us_foreign["Activity End Date"]]

print("out of Activity Start Date:", len(out_of_range_start))
print("out of Activity End Date:", len(out_of_range_end))
print("Start after End:", len(wrong_order))


# %%
from datetime import datetime

us_foreign["Activity Start Date"] = pd.to_datetime(us_foreign["Activity Start Date"], errors="coerce")
us_foreign["Activity End Date"] = pd.to_datetime(us_foreign["Activity End Date"], errors="coerce")

min_year = 1946
max_year = 2025

out_of_range_end = us_foreign[
    (us_foreign["Activity End Date"].dt.year < min_year) |
    (us_foreign["Activity End Date"].dt.year > max_year)
]
print(f"out of End Date: {len(out_of_range_end)}")

start_after_end = us_foreign[
    us_foreign["Activity Start Date"] > us_foreign["Activity End Date"]
]
print(f"start after end: {len(start_after_end)}")

us_foreign.loc[out_of_range_end.index, "Activity End Date"] = \
    us_foreign.loc[out_of_range_end.index, "Activity Start Date"] + pd.Timedelta(days=1)

us_foreign.loc[start_after_end.index, "Activity End Date"] = \
    us_foreign.loc[start_after_end.index, "Activity Start Date"] + pd.Timedelta(days=1)

print("✅")


# %%
import re

pattern = re.compile(r'^[A-Z]{3,4}$')

invalid_country_code = us_foreign[
    us_foreign['Country Code'].notna() & 
    (~us_foreign['Country Code'].astype(str).str.match(pattern))
]

# Report
print("Invalid Country Code count:", len(invalid_country_code))
if not invalid_country_code.empty:
    print("Sample invalid values:\n", invalid_country_code['Country Code'].head())

us_foreign = us_foreign.drop(invalid_country_code.index).reset_index(drop=True)
print("✅ Cleaned Country Code. Remaining rows:", len(us_foreign))


# %%
us_foreign["Income Group ID"] = us_foreign["Income Group ID"].astype("int8")

# %%
valid_acronyms = {"LIC", "LMIC", "UMIC", "HIC"}

invalid_mask = ~us_foreign["Income Group Acronym"].isin(valid_acronyms)
invalid_rows = us_foreign[invalid_mask & us_foreign["Income Group Acronym"].notna()]

print("Invalid Income Group Acronym count:", len(invalid_rows))
if not invalid_rows.empty:
    print("Sample invalid values:\n", invalid_rows["Income Group Acronym"].head())

# Mapping from ID to Acronym
id_to_acronym = {1: "LIC", 2: "LMIC", 3: "UMIC", 4: "HIC"}

us_foreign.loc[invalid_mask, "Income Group Acronym"] = (
    us_foreign.loc[invalid_mask, "Income Group ID"].map(id_to_acronym)
)

final_invalid_mask = ~us_foreign["Income Group Acronym"].isin(valid_acronyms)
final_invalid_rows = us_foreign[final_invalid_mask & us_foreign["Income Group Acronym"].notna()]

print("Rows dropped after repair:", len(final_invalid_rows))

us_foreign = us_foreign.drop(final_invalid_rows.index).reset_index(drop=True)

print("✅ Cleaned Income Group Acronym. Value counts:")
print(us_foreign["Income Group Acronym"].value_counts())


# %%
us_foreign["Managing Agency ID"] = us_foreign["Managing Agency ID"].astype("int8")

# %%
col = "Managing Agency Acronym"

# Mask for invalids: NaN or not a string
invalid_mask = us_foreign[col].isna() | (~us_foreign[col].apply(lambda x: isinstance(x, str)))

# Extract invalid rows
invalid_rows = us_foreign[invalid_mask]

print(f"Invalid {col} count:", len(invalid_rows))
if not invalid_rows.empty:
    print("Sample invalid values:\n", invalid_rows[col].head())

# Drop invalids
us_foreign = us_foreign[~invalid_mask].reset_index(drop=True)

print(f"✅ Cleaned {col}. Unique valid values now:")
print(us_foreign[col].unique()[:20])  # show first 20
print("dtype:", us_foreign[col].dtype)

# %%
us_foreign.shape

# %%
us_foreign["Implementing Partner Category ID"] = us_foreign["Implementing Partner Category ID"].astype("int8")

# %%
invalid_values = us_foreign[~us_foreign["Funding Agency Acronym"].apply(lambda x: isinstance(x, str))]["Funding Agency Acronym"]

print("Count of invalid values:", len(invalid_values))
print("Sample of invalid values:", invalid_values.head())

us_foreign = us_foreign[us_foreign["Funding Agency Acronym"].apply(lambda x: isinstance(x, str))]
print("Remaining unique values:", us_foreign["Funding Agency Acronym"].unique())

# %%
invalid_count = us_foreign[~us_foreign["Transaction Date"].apply(lambda x: isinstance(x, str))].shape[0]

print("Number of invalid Transaction Date rows:", invalid_count)

# %%
mask_numeric = us_foreign['Transaction Date'].apply(lambda x: isinstance(x, (int, float)))

us_foreign.loc[mask_numeric, 'Transaction Date'] = (
    '01JAN' + (np.floor(us_foreign.loc[mask_numeric, 'Transaction Date']) + 2000).astype(int).astype(str)
)

us_foreign['Transaction Date'] = pd.to_datetime(
    us_foreign['Transaction Date'], format='%d%b%Y', errors='coerce'
)

print(us_foreign['Transaction Date'].head(20))


# %%
total_rows = len(us_foreign)
print(f"Total rows before cleaning: {total_rows}")

temp_dates = pd.to_datetime(us_foreign['Transaction Date'], format='%d%b%Y', errors='coerce')

invalid_count = temp_dates.isna().sum()
print(f"Number of invalid Transaction Date rows: {invalid_count}")

print("Sample invalid Transaction Date values:")
print(us_foreign.loc[temp_dates.isna(), 'Transaction Date'].head(10))

us_foreign = us_foreign.loc[~temp_dates.isna()].copy()

after_delete_rows = len(us_foreign)
deleted_count = total_rows - after_delete_rows
print(f"Number of deleted rows: {deleted_count}")
print(f"Total rows after deletion: {after_delete_rows}")

us_foreign['Transaction Date'] = temp_dates[~temp_dates.isna()].dt.strftime('%d%b%Y')

edited_count = after_delete_rows
print(f"Number of rows successfully edited/formatted: {edited_count}")

print("Sample Transaction Date after cleaning:")
print(us_foreign['Transaction Date'].head(10))


# %%
pd.set_option("display.float_format", "{:,.0f}".format)
initial_rows = len(us_foreign)
col = "activity_budget_amount"

invalid_mask = pd.to_numeric(us_foreign[col], errors='coerce').isna()
invalid_count = invalid_mask.sum()

if invalid_count > 0:
    print(f"[INVALID] Found {invalid_count} invalid values in '{col}'.")
    print("Sample invalid values:", us_foreign.loc[invalid_mask, col].unique()[:5])
    us_foreign = us_foreign.loc[~invalid_mask]
else:
    print(f"[OK] No invalid values in '{col}'.")

us_foreign[col] = pd.to_numeric(us_foreign[col], errors='coerce')

negative_mask = us_foreign[col] < 0
negative_count = negative_mask.sum()

if negative_count > 0:
    print(f"[NEGATIVE] Found {negative_count} negative values in '{col}'.")
    print("Sample negative values:", us_foreign.loc[negative_mask, col].unique()[:5])
    us_foreign = us_foreign.loc[~negative_mask]
else:
    print(f"[OK] No negative values in '{col}'.")

if (us_foreign[col] % 1 == 0).all():
    us_foreign[col] = us_foreign[col].astype("Int64")
    print(f"[INFO] Converted '{col}' to Int64 for efficiency.")
else:
    print(f"[INFO] Column '{col}' kept as float64 (has decimals).")

final_rows = len(us_foreign)
dropped_rows = initial_rows - final_rows

print(f"\n[SUMMARY] Cleaned column: '{col}'")
print(f" - Initial rows: {initial_rows}")
print(f" - Dropped rows: {dropped_rows}")
print(f" - Remaining rows: {final_rows}")

print("Sample cleaned values:", us_foreign[col].head(10).tolist())

# %%
initial_rows = len(us_foreign)
col = "Managing Sub-agency or Bureau Acronym"

invalid_mask = ~us_foreign[col].apply(lambda x: isinstance(x, str))
invalid_count = invalid_mask.sum()

if invalid_count > 0:
    print(f"[INVALID] Found {invalid_count} invalid values in '{col}'.")
    print("Sample invalid values:", us_foreign.loc[invalid_mask, col].unique()[:5])
    us_foreign = us_foreign.loc[~invalid_mask]
else:
    print(f"[OK] No invalid values in '{col}'.")

nan_mask = us_foreign[col].isna()
nan_count = nan_mask.sum()
if nan_count > 0:
    print(f"[NaN] Found {nan_count} NaN values in '{col}'. Deleting them.")
    us_foreign = us_foreign.loc[~nan_mask]

final_rows = len(us_foreign)
dropped_rows = initial_rows - final_rows

print(f"\n[SUMMARY] Cleaned column: '{col}'")
print(f" - Initial rows: {initial_rows}")
print(f" - Dropped rows: {dropped_rows}")
print(f" - Remaining rows: {final_rows}")

print("Sample cleaned values:", us_foreign[col].unique()[:10])


# %%
def quick_clean_check(df, high_card_thresh=0.9):
    n = len(df)
    report = []

    for col in df.columns:
        issues = []

        # null check
        null_pct = df[col].isna().mean()
        if null_pct > 0:
            issues.append(f"NaN: {null_pct:.1%}")

        # dtype check
        if df[col].dtype == "object":
            dtype_note = "categorical"
        elif pd.api.types.is_numeric_dtype(df[col]):
            dtype_note = "numeric"
        else:
            dtype_note = str(df[col].dtype)

        # high cardinality check (برای ستون‌های cat یا object)
        uniq_ratio = df[col].nunique(dropna=True) / n
        if uniq_ratio > high_card_thresh and df[col].dtype == "object":
            issues.append(f"high cardinality ({uniq_ratio:.1%})")

        # result
        if issues:
            status = "⚠️ " + ", ".join(issues)
        else:
            status = "✅ clean"

        report.append((col, dtype_note, status))

    # ساخت دیتافریم خروجی
    report_df = pd.DataFrame(report, columns=["Column", "Type", "Status"])
    display(report_df)


# اجرا
quick_clean_check(us_foreign)



