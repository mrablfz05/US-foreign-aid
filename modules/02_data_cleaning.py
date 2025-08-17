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
us_foreign["Country ID"].nunique() # 253
us_foreign["Country Code"].head(3) #AFG
us_foreign["Country Code"][152000: 152005] # BDG
us_foreign["Country Code"][1520000: 1520005] # LBR
us_foreign["Country Code"][3520000: 3520005] # CNA

# %%
us_foreign["Country Name"].head() #Afghanistan
us_foreign["Country Name"][450000: 450005] #Colombia
us_foreign["Country Name"][950000: 950005] #Guinea

# %%
# Country ID => 4
# Country Code => AFG
# Country Name => Afghanistan

df_countries = us_foreign[['Country Code', 'Country Name']].drop_duplicates().reset_index(drop=True)
df_countries.head()

# %%
us_foreign = us_foreign.drop(columns=["Country Name"])
us_foreign.head(1)

# %%
us_foreign["Region ID"].head()
us_foreign["Region Name"].head()

# %%
us_foreign["Region ID"].unique() # array([4, 2, 3, 5, 6, 1, 7])
us_foreign["Region Name"].unique()

# %%
us_foreign["Region Name"].isnull().sum()

# %%
# All Income columns have null values
us_foreign["Income Group ID"].unique()
us_foreign["Income Group Name"].unique()
us_foreign["Income Group Acronym"].unique()

# %%
# each column have about 815000 nulls
us_foreign["Income Group ID"].isnull().sum()
us_foreign["Income Group Name"].isnull().sum()
us_foreign["Income Group Acronym"].isnull().sum()

# %%
us_foreign["Income Group Name"].unique() #Low Income Country, Upper Middle Income Country and ...
us_foreign = us_foreign.drop(columns=["Income Group Name"])
us_foreign.head(1)


# %%
us_foreign["Income Group Acronym"].unique()

# %%
us_foreign["Managing Agency ID"].unique() # 1, 2, 3, 15, 23 and ...
us_foreign["Managing Agency Name"].unique() #Department of State, Department of Commerce and ...
us_foreign["Managing Agency Acronym"].unique() # have around 700 null values but 2 other not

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
us_foreign["Implementing Partner Category ID"].unique()
us_foreign["Implementing Partner Category ID"].isnull().sum()
us_foreign = us_foreign.dropna(subset=["Implementing Partner Category ID"])
us_foreign.shape

# %%
us_foreign["Implementing Partner Category Name"].value_counts()
us_foreign["Implementing Partner Category Name"].unique()

# %%
us_foreign = us_foreign.drop(columns=["Implementing Partner Sub-category ID", "Implementing Partner Sub-category Name"])
us_foreign.shape

# %%
us_foreign = us_foreign.drop(columns=["Funding Agency Name"])
us_foreign.shape

# %%
us_foreign = us_foreign.drop(columns=["Activity ID", "Activity Name"])
us_foreign.shape

# %%
us_foreign = us_foreign.drop(columns=["Activity Description"])
us_foreign.shape

# %%
us_foreign["Activity Start Date"].unique()
us_foreign["Activity End Date"].unique()

# %%
print(us_foreign["Activity Start Date"].isnull().sum()) # about 3,000,000 nulls
print(us_foreign["Activity End Date"].isnull().sum()) # about 2,700,000 nulls

# %%
us_foreign["Activity Project Number"].head()
us_foreign["Managing Sub-agency or Bureau Acronym"].unique()

# %%
us_foreign = us_foreign.drop(columns=["Activity Project Number"])
us_foreign.head(5)

# %%
us_foreign["Transaction Type ID"].value_counts() # 2, 3
us_foreign["Transaction Type Name"].value_counts() #Disbursements, Obligations
us_foreign["Transaction Date"].value_counts()

# %%
us_foreign["Transaction Date"].isnull().sum() # about 2,800,000
us_foreign["Transaction Type ID"].isnull().sum() # No nulls
us_foreign["Transaction Type Name"].isnull().sum() # No nulls

# %%
us_foreign["Current Dollar Amount"].unique() # shape(680,000)
us_foreign["Constant Dollar Amount"].unique() # shape(780,000)

# %%
us_foreign["Current Dollar Amount"].isnull().sum()
us_foreign["Constant Dollar Amount"].isnull().sum()

# %%
us_foreign["Constant Dollar Amount"][780000: 780010]

# %%
us_foreign["Current Dollar Amount"][780000: 780010]

# %%
us_foreign["Current Dollar Amount"].describe()
us_foreign["Constant Dollar Amount"].describe()

# %%
us_foreign["aid_type_id"].unique()
us_foreign["aid_type_name"].unique()

# %%
us_foreign["Submission ID"].unique()
us_foreign["submission_activity_id"].unique()

# %%
us_foreign.shape # (3826960, 45)
print(us_foreign.columns.tolist())

# %%
us_foreign["activity_budget_amount"].unique()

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
def inspect_dataframe(df, show_top=80):
    total_mem = df.memory_usage(deep=True).sum() / 1024**2
    print(f"Rows: {len(df):,}    Columns: {df.shape[1]}    Memory (deep): {total_mem:.2f} MB\n")

    rows = len(df)
    records = []
    for col in df.columns:
        s = df[col]
        dtype = s.dtype
        nonnull = s.notna().sum()
        null_pct = 100 * (1 - nonnull/rows)
        nunique = s.nunique(dropna=True)
        uniq_ratio = nunique / rows
        avg_len = np.nan
        if s.dtype == 'object':
            avg_len = s.dropna().astype(str).str.len().mean()
        records.append((col, str(dtype), nonnull, f"{null_pct:.2f}%", nunique, f"{uniq_ratio:.4f}", avg_len))

    stats = pd.DataFrame(records, columns=[
        "column", "dtype", "non_null_count", "null_percent", "nunique", "unique_ratio", "avg_str_len_if_obj"
    ])
    stats = stats.sort_values(by="null_percent", ascending=True)
    pd.set_option('display.max_rows', show_top)
    display(stats)
    pd.reset_option('display.max_rows')
    return stats



# %%
stats = inspect_dataframe(us_foreign)

# %%
def suggest_drop_columns(df, null_thresh=0.75, long_text_len=200, high_card_ratio=0.9):
    candidates = []
    n = len(df)
    for col in df.columns:
        null_pct = df[col].isna().mean()
        if null_pct >= null_thresh:
            candidates.append((col, 'high_null', null_pct))
            continue
        if df[col].dtype == 'object':
            avg_len = df[col].dropna().astype(str).str.len().mean()
            nuniq = df[col].nunique(dropna=True)
            uniq_ratio = nuniq / n
            if avg_len is not None and avg_len > long_text_len:
                candidates.append((col, 'long_text', avg_len))
            elif uniq_ratio > high_card_ratio:
                candidates.append((col, 'high_cardinality', uniq_ratio))
    cand_df = pd.DataFrame(candidates, columns=["column","reason","value"]).sort_values("reason")
    display(cand_df)
    return cand_df

suggest_drop_columns(us_foreign, null_thresh=0.75)


# %%
# -----------------------------
# Step: Mid/High Null Imputation using LightGBM
# -----------------------------

# %%
import re, gc, warnings
from lightgbm import LGBMClassifier, LGBMRegressor
from tqdm import tqdm
import pandas as pd
import numpy as np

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
MEANINGFUL_REGEX = re.compile(r'(?i)(name|acronym|code|date)')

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
target_cols = [c for c in all_cols if missing_mask[c].any()]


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
    mask = meaningful_backup[col].notna()
    us_foreign.loc[mask, col] = meaningful_backup.loc[mask, col]

if "Country Code" in meaningful_backup.columns:
    mask = meaningful_backup["Country Code"].notna()
    us_foreign.loc[mask, "Country Code"] = meaningful_backup.loc[mask, "Country Code"]

if "Income Group ID" in us_foreign.columns and "Income Group Acronym" in us_foreign.columns:
    mapping = dict(zip(us_foreign["Income Group ID"], meaningful_backup["Income Group Acronym"]))
    us_foreign["Income Group Acronym"] = us_foreign["Income Group ID"].map(mapping).fillna(us_foreign["Income Group Acronym"])

if "Managing Sub-agency or Bureau ID" in us_foreign.columns and "Managing Sub-agency or Bureau Acronym" in us_foreign.columns:
    mapping = dict(zip(us_foreign["Managing Sub-agency or Bureau ID"], meaningful_backup["Managing Sub-agency or Bureau Acronym"]))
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
check_cols = [
    "Country Code", 
    "Income Group Acronym", 
    "Managing Sub-agency or Bureau Acronym",
    "Activity Start Date",
    "Activity End Date",
    "Transaction Date"
]

print("✅ Check 10 lines of important cols:")
display(us_foreign[check_cols].head(10))

print("\n✅ Check Dtype:")
for col in check_cols:
    print(f"{col}: {us_foreign[col].dtype}")


# %%
from pandas.api.types import is_categorical_dtype

def check_invalid_values(df: pd.DataFrame):
    issues = {}
    
    for col in df.columns:
        if is_categorical_dtype(df[col]):
            invalid = df[col].apply(lambda x: isinstance(x, (int, float)) and not pd.isna(x))
            if invalid.any():
                issues[col] = df[col][invalid].unique().tolist()
        elif "date" in col.lower():
            invalid = df[col].apply(lambda x: isinstance(x, (int, float)) or not re.match(r'\d{2}[A-Z]{3}\d{4}', str(x)))
            if invalid.any():
                issues[col] = df[col][invalid].unique().tolist()
    
    if not issues:
        print("✅ No Not Allowed Value!")
    else:
        print("⚠️ Find Not Allowed Value:")
        for col, vals in issues.items():
            print(f"{col}: {vals}")

check_invalid_values(us_foreign)


# %%
# Check if model based gbm for filling nulls works or not
null_percentage = us_foreign.isnull().sum() * 100 / len(us_foreign)
null_percentage_formatted = null_percentage.apply(lambda x: f"{x:.2f}%")
null_percentage_formatted


