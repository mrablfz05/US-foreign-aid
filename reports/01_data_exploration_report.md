
# 📊 US Foreign Aid Dataset – Statistical EDA Report

**📁 GitHub Repository:** [US-foreign-aid](https://github.com/mrablfz05/US-foreign-aid)
**📦 Dataset Source:** [US Foreign Aid Dataset on OpenICPSR](https://foreignassistance.gov/data)
**📄 Data Dictionary:** [ForeignAssistance.gov Data Dictionary PDF](https://s3.amazonaws.com/files.explorer.devtechlab.com/DataDictionary_ForeignAssistancegov.pdf)

---

## 🧠 Project Objective

This project aims to explore, understand, and model historical United States foreign aid transactions using machine learning. The end goal is to **predict future foreign aid funding trends per country**.

---

## 📌 Dataset Overview

- **Total Rows**: ~3,800,000
- **Total Columns**: 56
- **Time Range**: 1946 to 2025

---

## 📋 Column Summary

The dataset includes detailed metadata on:
- Country, Region, and Income classification
- Funding agencies and sub-agencies
- Implementing partners and categories
- Sector and objective classifications
- Activity information (name, description, ID, number, etc.)
- Transaction info (amounts, types, fiscal years, and dates)

[Click here for full column definitions in the official data dictionary.](https://s3.amazonaws.com/files.explorer.devtechlab.com/DataDictionary_ForeignAssistancegov.pdf)

---

## 📊 Key Data Quality Insights

### ❌ Null Value Summary (selected columns only):
| Column                        | Null Count   | % Missing     |
|------------------------------|--------------|---------------|
| Funding Agency Acronym       | 907          | 0.02%         |
| Activity Project Number      | 1,437,073    | 37.55%        |
| Activity Start Date          | 3,133,600    | 81.87%        |
| Activity End Date            | 2,712,061    | 70.86%        |
| Transaction Date             | 282,065      | 7.37%         |
| activity_budget_amount       | 2,868,767    | 74.96%        |

> These values suggest that `Activity Start/End Dates` and `activity_budget_amount` have high levels of missing data, which may require imputation, dropping, or alternative strategies.

---

## 🧮 Unique Value Counts (Top Columns)

| Column Name                        | Unique Values |
|-----------------------------------|----------------|
| Constant Dollar Amount            | 784,747        |
| Current Dollar Amount             | 680,610        |
| Activity ID                       | 278,913        |
| Activity Description              | 123,671        |
| Implementing Partner Name         | 14,093         |
| Fiscal Year                       | 160            |
| Activity End Date                 | 6,118          |
| Transaction Date                  | 4,030          |

---

## 📌 Selected Column Insights

### 🌍 Region Name Values:
- South and Central Asia
- Europe and Eurasia
- Middle East and North Africa
- Sub-Saharan Africa
- Western Hemisphere
- East Asia and Oceania
- World

### 💰 Income Group Name Values:
- Low Income Country
- Lower Middle Income Country
- Upper Middle Income Country
- High Income Country

### 🏛️ Funding Agency Acronym Values:
Examples include: `USAID`, `STATE`, `DOD`, `AGR`, `HHS`, `DOE`, `DOC`, `NASA`, `EOP`, etc.

### 👥 Implementing Partner Categories:
- Government
- Universities and Research Institutes
- NGO
- Church and Faith Based
- Multilateral
- Public and Private Partnerships
- Enterprises
- Networks

---

## 📈 Funding Trend Snapshot (Top 10 Fiscal Years by Total Aid)

| Fiscal Year | Total Current Dollar Amount |
|-------------|------------------------------|
| 2023        | 125,941,342,713              |
| 2022        | 93,149,344,738               |
| 2024        | 80,128,294,658 + 62,042,941,271 |
| 2011        | 60,575,194,350               |
| 2008        | 59,341,978,171               |
| 2009        | 58,122,429,930               |
| 2012        | 57,847,041,193               |
| 2015        | 57,005,668,124               |

---

## 📦 Summary Statistics (activity_budget_amount)

```
Count:     958,546
Mean:      107,879,300
Std Dev:   530,980,400
Min:       -6,327,678
25%:       3,799,372
Median:    17,114,630
75%:       54,121,690
Max:       27,513,750,000
```

---

## 🧭 Next Steps

- Handle missing values (especially for start/end dates and budget)
- Feature engineering & encoding categorical data
- Time-series feature creation based on `Fiscal Year` and `Transaction Date`
- Train ML models for prediction (e.g., regression, time series forecasting)
- Visualize trends and model outputs

---

📌 **Maintained by [@mrablfz05](https://github.com/mrablfz05)**
📁 **Repository:** [US Foreign Aid on GitHub](https://github.com/mrablfz05/US-foreign-aid)