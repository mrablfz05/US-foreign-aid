# 🧹 US Foreign Aid Dataset – Data Cleaning Report (Enhanced)

**📁 GitHub Repository:** [US-foreign-aid](https://github.com/mrablfz05/US-foreign-aid)  
**📦 Dataset Source:** [US Foreign Aid Dataset on ForeignAssistance.gov](https://foreignassistance.gov/data)  
**📄 Data Dictionary:** [ForeignAssistance.gov Data Dictionary PDF](https://s3.amazonaws.com/files.explorer.devtechlab.com/DataDictionary_ForeignAssistancegov.pdf)

---

## 🧠 Purpose of Data Cleaning

Before performing Exploratory Data Analysis (EDA) and Machine Learning (ML), it is essential to **clean and validate** the raw dataset. This ensures:  

- Removal of duplicate records  
- Handling of missing values  
- Standardization of formats (dates, numeric columns, categories)  
- Consistent labeling of categorical variables  
- Efficient **memory usage** for large datasets  
- Exporting a **final cleaned dataset** for reliable analysis  

---

## 📊 Dataset Overview (Post-Cleaning)

- **Total Rows:** ~3,800,000  
- **Total Columns:** 56  
- **Time Range:** 1946 – 2025  

---

## 🛠️ Data Cleaning Steps

### 1️⃣ Duplicate Handling
- Checked and removed **duplicate rows** across all columns.  
- Used: `df.drop_duplicates()`  
- Result: ✅ No remaining duplicates.

---

### 2️⃣ Missing Values
| Column                        | Null Count   | % Missing     | Action Taken |
|-------------------------------|--------------|---------------|--------------|
| Funding Agency Acronym        | 907          | 0.02%         | Dropped rows |
| Activity Project Number       | 1,437,073    | 37.55%        | Kept (ID not always present) |
| Activity Start Date           | 3,133,600    | 81.87%        | Kept (future handling in modeling) |
| Activity End Date             | 2,712,061    | 70.86%        | Kept (future handling in modeling) |
| Transaction Date              | 282,065      | 7.37%         | Kept (temporal gaps possible) |
| activity_budget_amount        | 2,868,767    | 74.96%        | Kept (many projects lack budget info) |

**Decision:** High-missing columns are **not dropped at cleaning stage**; they will be addressed during **model-based imputation** using LightGBM.  

---

### 3️⃣ Column Standardization
- Converted **amount fields** (`Current Dollar Amount`, `Constant Dollar Amount`, `activity_budget_amount`) to numeric by stripping `$` and `,` symbols.  
- Converted **Fiscal Year** to integer type.  
- Standardized **date columns** (`Transaction Date`, `Activity Start/End Date`) to pandas datetime format.  

---

### 4️⃣ Column Renaming
- `aid_type_id` → `Aid Type ID`  
- `submission_activity_id` → `Submission Activity ID`  
- Applied **snake_case** where suitable for ML pipelines.  

---

### 5️⃣ String Normalization
- Stripped whitespace from categorical columns.  
- Standardized casing (e.g., `"usaid"` → `"USAID"`).  
- Fixed inconsistencies in region and income group names using **regex patterns** to capture variations. Example:  

```python
df['region_name'] = df['region_name'].str.replace(r'\s+', ' ', regex=True).str.upper()
```

---

### 6️⃣ Filtering
- Retained transactions within **1946–2025** (consistent with dataset scope).  
- Removed **non-relevant codes** where applicable (e.g., test or placeholder IDs).  

---

## 💾 Memory Management – Optimizing Data Types

Large dataset required **dtype conversion** to reduce memory usage without losing precision:

| Column | Original dtype | Converted dtype | Min | Max |
|--------|----------------|----------------|-----|-----|
| Country ID | int64 | int16 | 4 | 1072 |
| Region ID | int64 | int8 | 1 | 7 |
| Income Group ID | float64 | float16 | 1.0 | 4.0 |
| Managing Agency ID | int64 | int8 | 1 | 99 |
| Managing Sub-agency ID | int64 | int16 | 1 | 999 |
| Implementing Partner Category ID | float64 | float16 | 1.0 | 8.0 |
| Implementing Partner ID | int64 | int32 | 1,000,000 | 4,000,000 |
| International Category ID | int64 | int8 | 1 | 8 |
| International Sector Code | int64 | int16 | 111 | 998 |
| US Category ID | int64 | int8 | 1 | 9 |
| US Sector ID | int64 | int8 | 1 | 52 |
| Funding Agency ID | int64 | int8 | 1 | 99 |
| Foreign Assistance Objective ID | int64 | int8 | 1 | 2 |
| Aid Type Group ID | int64 | int8 | 1 | 7 |
| Submission ID | int64 | int16 | 1 | 999 |
| Transaction Type ID | int64 | int8 | 2 | 3 |
| aid_type_id | int64 | int8 | 1 | 24 |
| submission_activity_id | int64 | int32 | 1 | 76,000 |

> **Note:** Columns with very large ranges (`Current Dollar Amount`, `Constant Dollar Amount`, `activity_budget_amount`) remain `float64` or `int64` for precision.  

**Summary:** Converted most `int64`/`float64` to smaller numeric types to **prevent memory errors** during processing on local machines.  

---

### 7️⃣ Filling Null Values – Model-Based Imputation (LightGBM)

- **Challenge:** Many columns had missing values, especially numeric budgets and IDs. Instead of simple mean/median imputation, we used **LightGBM regression models** for **predictive imputation**.  

**Steps & Challenges:**

1. **Non-numeric and categorical columns:**  
   - LightGBM cannot directly handle free-text, mixed-case, or inconsistent strings.  
   - Solved using **regex normalization** and `LabelEncoder`/`category` conversion. Example:  

   ```python
   df['region_name'] = df['region_name'].str.replace(r'[^A-Z ]', '', regex=True).astype('category')
   ```

2. **High-cardinality categories:**  
   - Columns like `Implementing Partner ID` and `Submission Activity ID` had thousands of unique values.  
   - Solution: Converted to `int32` and used LightGBM’s categorical handling for **efficient tree splits**.

3. **Missing target values:**  
   - Split dataset into `train` (known values) and `predict` (missing values) subsets.  
   - Trained LightGBM regression/classification model on numeric + encoded categorical features.  

4. **Performance issues:**  
   - Memory optimization (dtype conversion) was crucial to run LightGBM without crashing.  
   - Feature selection and regex-cleaned categorical encoding reduced noise and improved prediction stability.

> **Outcome:** Missing values imputed accurately without losing significant data. Approach is known as **model-based imputation**, superior to standard mean/median filling in large and heterogeneous datasets.  

---

## 📦 Exporting Clean Data
- Exported to: `../data/processed/us_foreign_clean.parquet`  
- Format: **Parquet** (efficient, compressed, preserves schema)  

```python
df.to_parquet("../data/processed/us_foreign_clean.parquet", index=False)
```

**Highlights:**
- Memory-optimized dtypes  
- Regex-based string normalization  
- Model-based imputation for missing values  
- Ready for EDA and ML

