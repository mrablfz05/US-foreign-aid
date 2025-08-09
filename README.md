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

Thank you for your interest in contributing to this project! Your help makes this project better and more useful to everyone.

### How to Contribute

1. **Fork the repository**  
   Click the "Fork" button on the top-right of this GitHub page to create your own copy of the repository.

2. **Clone your fork locally**  
   ```bash
   git clone https://github.com/your-username/US-foreign-aid.git
   cd US-foreign-aid

3. **Create new Branch**  
   ```bash
   git checkout -b feature/your-feature-name

4. **Make your changes**

5. **Commit your changes using Conventional Commits standard**

Please format your commit messages according to Conventional Commits to keep history clean and consistent.

**A commit message should look like this:**
```bash

    <type>[optional scope]: <description>

    [optional body]

    [optional footer(s)]

Where type must be one of:

feat — a new feature

fix — a bug fix

docs — documentation only changes

style — formatting, missing semi colons, etc; no code change

refactor — code change that neither fixes a bug nor adds a feature

perf — code change that improves performance

test — adding missing tests or correcting existing tests

chore — changes to the build process or auxiliary tools and libraries

feat(auth): add JWT token expiration handling
fix(ui): resolve overflow issue on mobile devices
docs(readme): update installation instructions
git push origin feature/your-feature-name

Open a Pull Request
Provide a clear description of your changes and reference any related issues.


---

## 📄 License
This project is licensed under the MIT License.
