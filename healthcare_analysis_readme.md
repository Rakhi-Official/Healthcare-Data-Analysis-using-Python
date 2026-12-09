# 🏥 Healthcare Data Analysis & Dashboard

An Exploratory Data Analysis (EDA) project and interactive web dashboard built with Python and Streamlit to analyze patient demographics, medical conditions, hospital billing trends, and admission patterns across 55,500 healthcare records.

---

## 📊 Key Metrics & Insights

From the analysis of **55,500 patient records**, the project uncovers the following high-level KPIs and business insights:
* **Total Billing Volume:** ~$1.42 Billion (`$1,417,432,043.40`)
* **Average Patient Bill:** `$25,539.32`
* **Average Length of Stay:** `15.51 days`
* **Top Medical Conditions:** Arthritis, Diabetes, Hypertension, Obesity, Cancer, and Asthma (evenly distributed across the dataset, with Obesity having the highest average billing at ~$25,806).
* **Insurance Providers:** Cigna leads in total billing volume (~$287.1M), followed closely by Medicare and Blue Cross.
* **Demographics:** The `41–60` and `61–80` age brackets represent the largest patient groups.

---

## 🚀 Features

1. **Jupyter Notebook EDA (`Healthcare_Analysis.ipynb`):**
   * Data quality checks (missing values and duplicate detection).
   * Feature engineering (`Stay Days` calculation from admission/discharge dates and `Age Group` categorization).
   * Univariate & bivariate visualizations using `Matplotlib` and `Seaborn` (count plots, billing distribution histograms with KDE, monthly admission/billing time-series trends, pivot tables, and correlation heatmaps).
2. **Interactive Dashboard (`Healthcare_.py`):**
   * Built with **Streamlit** to display real-time KPI metrics (`Total Patients`, `Average Billing`) and interactive bar charts of medical conditions.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Data Manipulation:** Pandas, NumPy
* **Data Visualization:** Matplotlib, Seaborn
* **Web Dashboard:** Streamlit

---

## 📁 Project Structure

```text
├── Healthcare_.py              # Streamlit interactive dashboard application
├── Healthcare_Analysis.ipynb   # Jupyter Notebook with full EDA & visualizations
├── healthcare_dataset.csv      # Dataset containing 55,500 patient records
└── README.md                   # Project documentation
```

---

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Install the required dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn streamlit
   ```

3. **Update the dataset path:**
   Ensure `healthcare_dataset.csv` is in the project root directory and update the file path in `Healthcare_.py` and the notebook to a relative path:
   ```python
   df = pd.read_csv("healthcare_dataset.csv")
   ```

4. **Run the Streamlit Dashboard:**
   ```bash
   streamlit run Healthcare_.py
   ```

---

## 💡 Business Recommendations

* **Resource Allocation:** Prepare staffing and inventory around top conditions (Arthritis, Diabetes, Hypertension) and peak age demographics (`41–80`).
* **Financial Auditing:** Monitor high-billing admission types (e.g., Urgent Obesity cases and Elective Diabetes procedures) and review negative billing anomalies found in the raw data.
* **Hospital & Provider Partnerships:** Leverage insurance billing volume data (Cigna, Medicare) to streamline claim processing.