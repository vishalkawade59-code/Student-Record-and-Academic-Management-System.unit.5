# Student Academic Performance Analytics Dashboard

A complete, modular Python **Student Record and Academic Management System – Academic Performance Analytics Dashboard** demonstrating practical **Python 3, NumPy, Pandas, Exploratory Data Analysis (EDA), Matplotlib, Seaborn, Plotly, Streamlit, Jupyter Notebooks, and PDF/CSV Report Generation**.

Every KPI, chart, insight, leaderboard, and downloadable report is dynamically calculated from the active dataset (sample 120-student dataset, uploaded custom CSV, or imported legacy Student Academic Management System CSV export).

---

## Key Features

- **Dataset Management & Legacy SMS Import:**
  - Built-in realistic dataset of **120 unique students (480 subject records)** across 5 engineering departments, 6 semesters, and 3 academic years.
  - Built-in **uncleaned sample dataset** (`student_records_raw_dirty.csv`) and **legacy SMS export sample** (`legacy_sms_export_sample.csv`) for testing.
  - Automatic column alias mapping (`roll_no`, `full_name`, `branch`, `sem`, `cie_marks`, `see_marks`, `attendance_pct`, etc.) and auto-derivation of `Total Marks` and `Grade`.
  - Duplicate detection, missing value strategies (`median`, `mean`, `drop`, `zero`), numerical range validation, and cleaned CSV export.
- **NumPy Numerical Engine (`src/numpy_analysis.py`):**
  - Vectorized calculation of Mean, Median, Min, Max, Standard Deviation, Variance, Quartiles, Attendance statistics, Subject-wise NumPy masks, and Pearson correlation.
- **Pandas Analytics & EDA (`src/pandas_analysis.py`, `src/eda.py`):**
  - Dynamic filtering, sorting, grouping, Top 10 Student Leaderboard, Subject Difficulty classification, Department & Semester comparisons, At-Risk Student identification, and automated answers to 8 core EDA questions.
- **Visualizations (`src/visualizations.py`):**
  - **Matplotlib & Seaborn:** Bar Charts, Donut/Pie Charts, Count Plots, Line Graphs, Histograms + KDE, Box Plots, and Correlation Heatmaps.
  - **Plotly:** Interactive Attendance vs. Marks Scatter with OLS Trendline, Grouped Department Breakdown, and Department × Semester Heatmap.
- **9-Page Dark Navy & Blue Accent Streamlit Dashboard (`app.py`):**
  1. Overview Dashboard
  2. Student Records
  3. Performance Analytics
  4. Attendance Analytics
  5. Subject Analysis
  6. Semester Comparison
  7. Data Cleaning
  8. Reports
  9. About Project
- **7 Downloadable Reports (CSV & PDF):**
  - Student Performance Report, Subject-wise Analysis Report, Attendance Report, Grade Distribution Report, Data Cleaning Report, Exploratory Data Analysis Report, and Academic Performance Summary.

---

## Project Structure

```text
Student Record and Academic Management System6th/
├── .streamlit/
│   └── config.toml                 # Dark Navy Streamlit theme configuration
├── data/
│   ├── student_academic_records.csv
│   ├── student_records_raw_dirty.csv
│   └── legacy_sms_export_sample.csv
├── docs/
│   ├── 01_problem_statement_and_dataset.md
│   ├── 02_algorithm_design_flowcharts_pseudocode.md
│   ├── 03_analytics_and_cleaning_reports.md
│   └── 04_dashboard_guide_and_user_manual.md
├── notebooks/
│   ├── 01_numpy_analysis.ipynb
│   └── 02_pandas_analysis.ipynb
├── reports/                        # Sample exported CSV & PDF reports
├── src/
│   ├── __init__.py
│   ├── constants.py
│   ├── dashboard_pages.py
│   ├── data_generator.py
│   ├── data_manager.py
│   ├── eda.py
│   ├── numpy_analysis.py
│   ├── pandas_analysis.py
│   ├── report_generator.py
│   ├── ui_theme.py
│   └── visualizations.py
├── tests/
│   ├── test_analytics.py
│   ├── test_data_manager.py
│   └── test_visualizations_and_reports.py
├── visualizations/                 # Exported Matplotlib & Seaborn PNG charts
├── app.py                          # Main Streamlit application
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation & Execution on Windows 11

### 1. Create and Activate a Virtual Environment (Recommended)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Generate Sample Datasets (Optional — already included in `data/`)
```powershell
python -m src.data_generator
```

### 4. Launch the Interactive Dashboard
```powershell
streamlit run app.py
```
The dashboard will open in your browser at `http://localhost:8501`.

### 5. Run Jupyter Notebooks
```powershell
jupyter notebook notebooks/
```

### 6. Run Automated Test Suite
```powershell
pytest -v
```
