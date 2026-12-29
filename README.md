# 📦 SmartStock AI

### AI-Powered Sales Forecasting & Intelligent Inventory Management System

SmartStock AI is a Data Science and Machine Learning project designed to analyze retail sales data, predict product demand, identify inventory shortages, and support smarter stock replenishment decisions.

## 🎯 Project Objectives

- Analyze historical retail sales data.
- Explore sales trends across products, categories, and regions.
- Build and compare Machine Learning models.
- Predict product sales demand.
- Identify products requiring stock replenishment.
- Provide an interactive business intelligence dashboard.

## 📊 Dataset Information

- **Total Records:** 73,100
- **Total Products:** 20
- **Total Categories:** 5
- **Total Regions:** 4
- **Dataset Type:** Retail Store Inventory

## 🧠 Machine Learning Models

The following models were trained and compared:

1. Linear Regression
2. Random Forest
3. Decision Tree
4. XGBoost

### Model Evaluation

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 68.95 | 88.09 | 0.3445 |
| Random Forest | 69.25 | 88.72 | 0.3351 |
| Decision Tree | 70.58 | 90.93 | 0.3016 |
| XGBoost | 69.23 | 88.62 | 0.3366 |

Linear Regression achieved the lowest RMSE among the tested models.

*Note: These are experimental results. Further validation and improvements are required before production use.*

## 📦 Inventory Management

The project includes:

- Stock status analysis.
- Required stock calculation.
- High, Medium, and Low replenishment priorities.
- Inventory replenishment recommendations.

## 📈 Interactive Dashboard

Built using **Streamlit and Plotly**.

### Dashboard Preview

![SmartStock AI Dashboard](screenshots/dashboard-overview.png)

### Dashboard Features

- Category-wise sales analysis.
- Region-wise sales analysis.
- Monthly sales trends.
- Interactive category, region, product, and date filters.
- Inventory replenishment analysis.
- CSV report download.
- Model performance comparison.
- Business insights.

## 🛠️ Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Streamlit
- Plotly
- Jupyter Notebook
- Git and GitHub

## 📁 Project Structure

```text
SmartStock-AI/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   ├── smartstock_encoder.pkl
│   └── smartstock_linear_regression.pkl
├── notebooks/
│   └── 01_project_introduction.ipynb
├── screenshots/
│   └── dashboard-overview.png
├── .gitignore
├── README.md
├── requirements.txt
└── requirements-lock.txt
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/mayur522007-art/SmartStock-AI.git
cd SmartStock-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open at:

`http://localhost:8501`

## ⚠️ Limitations

- Current model performance is experimental.
- Chronological validation is required for reliable future forecasting.
- Actual vs Predicted dashboard visualization currently uses illustrative sample values.
- Inventory recommendations use simplified replenishment rules.

## 👨‍💻 Author

**Mayur Bharambe**

Data Science & Machine Learning Portfolio Project

**GitHub:** [mayur522007-art](https://github.com/mayur522007-art)

**Project Repository:** [SmartStock AI](https://github.com/mayur522007-art/SmartStock-AI)

---

⭐ If you find this project interesting, feel free to explore the repository.