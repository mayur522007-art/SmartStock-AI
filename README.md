# SmartStock AI

### AI-Powered Sales Forecasting & Intelligent Inventory Management System

SmartStock AI is a Data Science and Machine Learning portfolio project that analyzes historical retail sales data, forecasts product demand, identifies inventory shortages, and generates stock replenishment recommendations.

The project combines data analysis, machine learning, and an interactive Streamlit dashboard to support data-driven retail inventory decisions.

## Project Objectives

- Analyze historical retail sales and inventory data.
- Explore sales trends across products, categories, and regions.
- Build and evaluate machine learning models.
- Forecast product demand using historical data.
- Identify products requiring stock replenishment.
- Generate inventory priority classifications.
- Present business insights through an interactive dashboard.

## Dataset Information

| Dataset Detail | Value |
|---|---:|
| Total Records | 73,100 |
| Products | 20 |
| Categories | 5 |
| Regions | 4 |

**Dataset Type:** Retail Store Inventory

The project includes raw retail data, processed datasets, inventory replenishment results, and chronological test predictions.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Visualization | Plotly, Matplotlib |
| Dashboard | Streamlit |
| Development | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## Machine Learning

The project explores multiple regression algorithms:

1. Linear Regression
2. Random Forest
3. Decision Tree
4. XGBoost

### Chronological Model Evaluation

The dashboard's headline metrics are from the trained chronological Linear Regression Pipeline.

| Evaluation Metric | Result |
|---|---:|
| MAE | 68.59 |
| MSE | 7,674.61 |
| RMSE | 87.60 |
| R-squared | 0.3447 |

The chronological test dataset contains 14,700 prediction records.

**Important:** Earlier random-split model comparison experiments are separate from the chronological evaluation. Their results should not be directly compared with the headline chronological metrics.

Model performance is experimental and requires further validation and improvement before production use.

## Inventory Management

SmartStock AI provides:

- Inventory level analysis.
- Required stock calculation.
- High, Medium, and Low replenishment priorities.
- Urgent reorder and planned reorder recommendations.
- Low-stock monitoring.
- Top 20 stock replenishment recommendations.

## Interactive Dashboard

The dashboard is developed using Streamlit and Plotly.

### Dashboard Preview

![SmartStock AI Dashboard](screenshots/dashboard-overview.png)

### Dashboard Features

- Interactive category filters.
- Region filters.
- Product filters.
- Date range filters.
- Category-wise sales analysis.
- Region-wise sales analysis.
- Monthly sales trends.
- Replenishment priority visualization.
- Filtered inventory data.
- CSV inventory report download.
- Top 20 stock replenishment recommendations.
- Business insights.
- Machine learning performance metrics.
- Actual vs Predicted sales visualization.
- Chronological prediction records.
- Priority-wise inventory summary.
- Stock status distribution.
- Premium dark dashboard styling.

## Project Structure

```text
SmartStock-AI/
|
|-- dashboard/
|   |-- app.py
|   |-- style.css
|
|-- data/
|   |-- raw/
|   |   |-- retail_store_inventory.csv
|   |
|   |-- processed/
|       |-- smartstock_final_dataset.csv
|       |-- inventory_replenishment_results.csv
|
|-- models/
|   |-- smartstock_chronological_pipeline.pkl
|   |-- smartstock_encoder.pkl
|   |-- smartstock_linear_regression.pkl
|
|-- notebooks/
|   |-- 01_project_introduction.ipynb
|
|-- reports/
|   |-- chronological_test_predictions.csv
|
|-- screenshots/
|   |-- dashboard-overview.png
|
|-- .gitignore
|-- README.md
|-- requirements.txt
|-- requirements-lock.txt
```

## Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/mayur522007-art/SmartStock-AI.git
cd SmartStock-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the following address in your browser:

```text
http://localhost:8501
```

## Limitations and Future Improvements

- Model performance is experimental and needs further validation.
- Forecasting accuracy can be improved through feature engineering and hyperparameter tuning.
- Inventory recommendations currently use simplified replenishment rules.
- Further testing with larger and more diverse retail datasets can improve generalization.
- Future improvements may include automated inventory alerts, advanced forecasting models, and deployment.

## Author

**Mayur Bharambe**

Data Science and Machine Learning Portfolio Project

- GitHub Profile: https://github.com/mayur522007-art
- Project Repository: https://github.com/mayur522007-art/SmartStock-AI

---

**SmartStock AI | Data Science & Machine Learning Portfolio Project | 2026**
