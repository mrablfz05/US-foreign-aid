# 🇺🇸 US Foreign Aid Analysis & Visualization (1946–2025)

An interactive and data-driven exploration of U.S. foreign aid from 1946 to 2025, featuring dynamic visualizations, animated plots, and insightful breakdowns by **country**, **region**, and **international categories**.

---

## 📑 Table of Contents
1. [Overview](#overview)
2. [Repository Structure](#repository-structure)
3. [Features](#features)
4. [Installation](#installation)
5. [Usage](#usage)
6. [Data Source](#data-source)
7. [Examples](#examples)
8. [Contributing](#contributing)
9. [License](#license)

---

## 📜 Overview
This project uses official U.S. foreign assistance data to:
- Analyze historical aid trends over nearly 80 years.
- Visualize patterns interactively with **Plotly** and **Streamlit dashboards**.
- Break down funding by **country**, **region**, and **international sector**.
- Export animated plots for presentation or web embedding.

---

## 📂 Repository Structure
```
US-foreign-aid/
│
├── data/                     # Raw and processed datasets
├── notebooks/                # Jupyter notebooks for EDA & preprocessing
├── plots/                    # Exported visualizations & animations
├── scripts/                  # Python scripts for data cleaning & plotting
├── README.md                 
└── requirements.txt
```

---

## 🌟 Features
- **Animated Bar Charts** – Aid by country/region/category over time.
- **Interactive Dashboards** – Searchable country insights via Streamlit.
- **Geospatial Views** – Choropleth maps showing aid distribution.
- **Trend Analysis** – Long-term funding patterns.
- **Category Analysis** – Breakdowns by “International Category Name” (excluding “Other”).

---

## ⚙️ Installation
```bash
# Clone the repository
git clone https://github.com/mrablfz05/US-foreign-aid.git
cd US-foreign-aid

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Usage
1. **Run EDA Notebooks**  
   Open `notebooks/` in Jupyter and execute step-by-step analysis.

2. **Generate Plots**  
   ```bash
   python scripts/generate_plots.py
   ```

3. **Run Dashboard**  
   ```bash
   streamlit run scripts/dashboard.py
   ```

4. **Export Animated Plots**  
   Plots are saved to `/plots` in HTML format for sharing.

---

## 📊 Data Source
Data is sourced from:  
[ForeignAssistance.gov](https://foreignassistance.gov/data) – Official U.S. government foreign aid dataset.

---

## 📸 Examples
### Aid by Top 10 Countries
![Animated Chart Example](plots/Top_10_Managing_Agencies_by_Aid_Amount.png)

### Aid Distribution Over Time
![Region Chart Example](plots/US_Foreign_Aid_Over_Time.png)

### Top 5 Countries Aid Distribution
![Region Chart Example](plots/Top_5_Countries_by_US_Foreign_Aid_(1946_2025_Every_2_Years).html)

---

## 🤝 Contributing
Pull requests are welcome!  
For major changes, please open an issue first to discuss your ideas.

---

## 📄 License
This project is licensed under the MIT License.
