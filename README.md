# European Scorers Analysis — Task 2

A data analysis project covering the **top goal scorers across Europe's top 5 football leagues** (2015–2023).  
Built with Python using Pandas, NumPy, Matplotlib, Seaborn, and BeautifulSoup.

---

## Project Structure

```
task2/
│
├── European scorers data/
│   ├── European_Scorers_Data.py       # Web scraper (Transfermarkt)
│   └── European_Scorers_Data.xlsx     # Raw scraped data
│
├── dirty data/
│   ├── scorers_data_dirty..py         # Script to generate dirty/messy data
│   ├── scorers_data_dirty.xlsx        # Dirty version of the dataset
│   └── European_Scorers_Dirty_Version.csv
│
├── data cleaned/
│   ├── data cleaning.py               # Data cleaning script
│   ├── scorers_data_cleaned.xlsx
│   └── scorers_data_final_version.xlsx
│
├── Analysis&visualization/
│   └── Analysis & Visualization .py   # Plots and charts
│
└── European_Scorers_Data.xlsx         # Master dataset
```

---

## What This Project Does

### 1. Data Collection (`European scorers data/`)
- Scrapes the top 25 scorers per season per league from **Transfermarkt**
- Covers **5 leagues**: Premier League, La Liga, Bundesliga, Serie A, Ligue 1
- Covers **9 seasons**: 2015/16 → 2023/24
- Saves results to an Excel file

### 2. Dirty Data Generation (`dirty data/`)
- Introduces **duplicate rows**, **missing values**, **outliers**, and **inconsistent name casing**
- Simulates a real-world messy dataset for cleaning practice

### 3. Data Cleaning (`data cleaned/`)
- Removes duplicates and empty rows
- Fixes and caps outlier goal values
- Fills missing values using league-level medians
- Forward-fills season and league columns
- Exports a clean final Excel file

### 4. Analysis & Visualization (`Analysis&visualization/`)
- **Bar Chart** — Top 10 goal scorers of all time
- **Pie Chart** — Goals share per league
- **Count Plot** — Number of scorers per league
- **Line Chart** — Total goals trend across seasons
- **Box Plot** — Goals distribution per league (with outlier detection)

---

## Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, manipulation |
| `numpy` | Numerical operations |
| `matplotlib` | Plotting and chart rendering |
| `seaborn` | Statistical visualizations |
| `requests` + `beautifulsoup4` | Web scraping |
| `openpyxl` | Excel file handling |

---

## How to Run

```bash
# 1. Install dependencies
pip install pandas numpy matplotlib seaborn requests beautifulsoup4 openpyxl

# 2. Scrape data (optional, raw data already included)
python "European scorers data/European_Scorers_Data.py"

# 3. Generate dirty data
python "dirty data/scorers_data_dirty..py"

# 4. Clean the data
python "data cleaned/data cleaning.py"

# 5. Run analysis and visualizations
python "Analysis&visualization/Analysis & Visualization .py"
```

---

## Author

**Yousef Mahmoud**  
GitHub: [@yousefmahmou812-cloud](https://github.com/yousefmahmou812-cloud)
