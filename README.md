# 📦 Inventory Reorder Intelligence

### Demand Forecasting | Stock Optimization | Replenishment Analytics

Inventory Reorder Intelligence is a Python-based inventory analytics application designed to help businesses make smarter stock replenishment decisions. It analyzes historical sales data, estimates product demand, calculates safety stock, identifies potential stockout risks, and generates actionable reorder recommendations.

The application provides an interactive Streamlit dashboard with inventory KPIs, demand analytics, SKU-level insights, and downloadable replenishment reports.

---

## 🎯 Project Overview

Managing inventory efficiently is essential for businesses to avoid two major problems:

- **Overstocking:** Excess inventory increases storage costs and ties up business capital.
- **Understocking:** Insufficient inventory can lead to stockouts, missed sales, and customer dissatisfaction.

This project addresses these challenges by combining historical sales analysis, demand estimation, and inventory planning calculations into a single dashboard.

## ✨ Key Features

### 1. Inventory Data Management
- Upload historical sales data through CSV files.
- Automatically generate sample inventory data.
- Validate uploaded datasets.
- Support multiple product SKUs.

### 2. Demand Forecasting
- Analyze historical product sales.
- Calculate recent average daily demand.
- Apply weighted moving averages.
- Estimate demand over a selected forecast horizon.

### 3. Intelligent Reorder Planning
- Calculate safety stock for each SKU.
- Determine reorder points using supplier lead times.
- Calculate recommended replenishment quantities.
- Estimate the purchase value of recommended orders.

### 4. Stockout Risk Detection
Classify inventory into three categories:

- **Healthy:** Current inventory is above the reorder threshold.
- **Reorder Now:** Inventory has reached or fallen below the reorder point.
- **Stockout Risk:** Current inventory may not cover expected demand during supplier lead time.

### 5. Interactive Analytics Dashboard
- Total active SKU count.
- Products requiring replenishment.
- Estimated purchase value.
- Average forecast daily demand.
- Inventory status visualization.
- Product-level demand history.

### 6. Report Generation
- Download prioritized reorder recommendations.
- Export inventory analysis in CSV format.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web dashboard |
| Pandas | Data processing and analysis |
| NumPy | Numerical and statistical calculations |
| CSV | Inventory data import and report export |

---

## 📂 Project Architecture

```text
inventory-reorder-intelligence/
│
├── app.py                 # Main Streamlit application
│
├── forecasting.py         # Demand forecasting logic
│
├── inventory.py           # Inventory validation and reorder calculations
│
├── data_generator.py      # Synthetic inventory dataset generation
│
├── requirements.txt       # Project dependencies
│
├── README.md              # Project documentation
│
└── .gitignore             # Git ignored files
```

## ⚙️ How the System Works

**Step 1 – Data Input**

The application loads historical sales data from an uploaded CSV file or generates a sample dataset.

**Step 2 – Data Validation**

The system checks required columns, numeric values, SKU identifiers, and date formats.

**Step 3 – Demand Estimation**

Historical sales are analyzed to estimate average daily demand using a weighted moving average.

**Step 4 – Safety Stock Calculation**

Safety stock is calculated using demand variability and supplier lead time.

**Step 5 – Reorder Point Calculation**

The application calculates the inventory level at which replenishment should be considered.

**Step 6 – Recommendation Generation**

The system estimates the required order quantity and purchase value.

**Step 7 – Dashboard Visualization**

Inventory insights are presented through interactive KPI cards, tables, and charts.

---

## 📊 Calculation Methodology

### 1. Weighted Average Demand

The application gives more importance to recent sales:

\[
D = 0.6D_{7} + 0.4D_{21}
\]

Where:

- \(D_7\) = Average demand over the latest 7 days.
- \(D_{21}\) = Average demand over the preceding 21 days.

### 2. Safety Stock

\[
SS = 1.65 \times \sigma_d \times \sqrt{L}
\]

Where:

- \(SS\) = Safety stock.
- \(\sigma_d\) = Standard deviation of daily demand.
- \(L\) = Supplier lead time in days.

### 3. Reorder Point

\[
ROP = (D \times L) + SS
\]

Where:

- \(ROP\) = Reorder point.
- \(D\) = Estimated average daily demand.
- \(L\) = Supplier lead time.

### 4. Recommended Order Quantity

\[
Q = \max(0,\ 30D + SS - S)
\]

Where:

- \(Q\) = Recommended order quantity.
- \(D\) = Estimated daily demand.
- \(S\) = Current stock.

---

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Visual Studio Code or another Python IDE.
- Git (for version control).

### Step 1 – Clone the Repository

```bash
git clone https://github.com/ayushman-ece/inventory-reorder-intelligence.git
```

### Step 2 – Open the Project

```bash
cd inventory-reorder-intelligence
```

### Step 3 – Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 4 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5 – Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

---

## 📁 Dataset Format

The application accepts CSV files containing the following columns:

| Column | Description |
|---|---|
| date | Sales transaction date |
| sku | Product identifier |
| units_sold | Units sold on that date |
| current_stock | Current available inventory |
| lead_time_days | Supplier delivery time |
| unit_cost | Cost per product unit |

Each row represents a SKU's sales record for a particular date. Inventory-related fields should reflect the latest stock information in the latest dated row.

---

## 🧪 Testing and Validation

The following scenarios can be used to test the application:

1. Launch the application without uploading a CSV.
2. Verify that the sample dataset loads.
3. Check inventory KPIs and reorder recommendations.
4. Select different SKUs and inspect demand history.
5. Download the generated reorder report.
6. Upload a valid external CSV file.
7. Upload invalid data and verify that validation errors are displayed.

---

## ⚠️ Limitations

- The forecasting approach uses weighted historical averages rather than advanced machine learning models.
- Promotions, holidays, sudden market changes, and complex seasonal patterns are not modeled.
- The safety-stock multiplier assumes simplified demand and lead-time conditions.
- Sample data is synthetically generated and should not be treated as actual business data.
- The application does not currently integrate with live ERP, warehouse, or supplier systems.

## 🔮 Future Improvements

- Integrate advanced machine learning forecasting models.
- Add supplier performance analytics.
- Introduce automatic purchase order generation.
- Add inventory transaction tracking.
- Implement user authentication and role-based access.
- Connect with external inventory management systems.
- Add demand seasonality and promotional analysis.

---

## 👨‍💻 Author

**Ayushman Tiwari**

GitHub: [@ayushman-ece](https://github.com/ayushman-ece)

---

## 📜 License

This project is developed for educational and portfolio purposes.

---

**Inventory Reorder Intelligence – Turning Historical Sales Data into Smarter Inventory Decisions.**