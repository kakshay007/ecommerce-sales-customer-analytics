# E-commerce Sales and Customer Analytics

An end-to-end business analytics project using the Brazilian Olist E-commerce dataset. This project explores sales performance, customer purchasing behaviour, product categories, payment preferences, geographic distribution, and delivery performance.

## Project Overview

The objective is to transform raw e-commerce data into actionable business insights using Python, SQL, and an interactive Streamlit dashboard.

The project covers:
- Dataset exploration and data quality assessment
- Data cleaning, preparation, and validation
- Exploratory data analysis (EDA)
- SQL-based business analysis using SQLite
- Interactive dashboard development using Streamlit and Plotly

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQL & SQLite
- Streamlit & plotly
- Power BI & DAX
- Plotly
- Jupyter Notebook

## Project Structure

\`\`\`text
ecommerce-sales-customer-analytics/
├── notebooks/
│   ├── 01_dataset_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   └── 04_sql_analysis.ipynb
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── images/
├── powerbi/
├── reports/
├── sql/
├── requirements.txt
├── .gitignore
└── README.md
\`\`\`

## Dataset

The project uses the Brazilian E-Commerce Public Dataset by Olist, containing approximately 100,000 orders from 2016 to 2018.

The data includes customers, orders, order items, payments, reviews, products, sellers, and geolocation information.

Raw and processed datasets are excluded from this repository. Download the original dataset and place its CSV files in `data/raw/` before running the notebooks.

## Key Business Findings

- **Sales:** The dataset contains 99,441 orders and approximately R$16.01 million in recorded payment value.
- **Product categories:** Health and beauty generated the highest category-level item revenue, at approximately R$1.26 million.
- **Payment preferences:** Credit cards accounted for approximately 78.34% of recorded payment value.
- **Customer behaviour:** Approximately 3.12% of unique customers placed more than one order during the observed dataset period.
- **Customer satisfaction:** The average review score was 4.09 out of 5.
- **Delivery performance:** Late-delivery reviews averaged 2.27, compared with 4.29 for early deliveries. This indicates a strong association between delivery performance and customer satisfaction, not proof of causation.
- **Geographic distribution:** São Paulo, Rio de Janeiro, and Minas Gerais together accounted for approximately 62.56% of recorded payment value.

## Interactive Dashboard

The interactive Streamlit dashboard provides a comprehensive view of e-commerce business performance, with a global date filter to explore different purchase periods.

### Dashboard Screenshots

**1. Executive Overview — KPIs and Monthly Sales**

![Executive Overview](images/executive_overview.png)

**2. Product Category Performance**

![Product Category Performance](images/product_categories.png)

**3. Customer Purchasing Behaviour**

![Customer Purchasing Behaviour](images/customer_behaviour.png)

**4. Customer Geographic Distribution**

![Customer Geographic Distribution](images/customer_geography.png)

**5. Payment Behaviour**

![Payment Behaviour](images/payment_behaviour.png)

**6. Delivery Performance and Customer Satisfaction**

![Delivery Performance and Customer Satisfaction](images/delivery_satisfaction.png)

## Running the Project

### 1. Clone the repository

\`\`\`bash
git clone https://github.com/kakshay007/ecommerce-sales-customer-analytics.git
cd ecommerce-sales-customer-analytics
\`\`\`

### 2. Create and activate a Conda environment

\`\`\`bash
conda create -n olist-analytics python=3.11 -y
conda activate olist-analytics
\`\`\`

### 3. Install dependencies

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Add the dataset

Download the Olist dataset and place the original CSV files in `data/raw/`.

### 5. Run the notebooks

Open JupyterLab:

\`\`\`bash
jupyter lab
\`\`\`

Run the notebooks in numerical order, starting with dataset understanding and ending with SQL analysis. The data preparation notebook generates the processed datasets and SQLite database.

### 6. Launch the dashboard

After generating the processed SQLite database:

\`\`\`bash
streamlit run dashboard/app.py
\`\`\`

## Analytical Considerations

- Missing values and unusual records were investigated rather than blindly removed or imputed.
- Delivery chronology anomalies were flagged and excluded from relevant delivery-performance comparisons.
- Customer repeat-purchase behaviour is measured only within the available observation period.
- Payment value and item-price revenue are treated as distinct metrics.
- Delivery and review relationships are interpreted as associations, not causal effects.

## Data Source

Brazilian E-Commerce Public Dataset by Olist, available on Kaggle.

---

## Power BI Dashboard

An interactive four-page Power BI report providing insights into sales performance, customer behaviour, payment patterns, and delivery operations.

**[Download Power BI Dashboard (.pbix)](Olist_Sales_Customer_Analytics.pbix)**

To explore the report, download the `.pbix` file and open it using [Microsoft Power BI Desktop](https://www.microsoft.com/en-us/power-platform/products/power-bi/desktop).

### Report Pages

1. **Executive Overview** – Key business KPIs, monthly payment trends, top product categories, and payment methods.
2. **Sales & Product Performance** – Product category revenue, monthly revenue trends, average item price, and order volume.
3. **Customer Analytics** – Customer distribution across states, repeat customer metrics, and order status.
4. **Payment & Delivery Performance** – Payment methods, order status, customer review distribution, and delivery performance analysis.

The report uses a relational data model, DAX measures, calculated columns, and synchronized date slicers to support interactive analysis.

### Dashboard Preview

#### 1. Executive Overview
![Executive Overview](powerbi/executive_overview.png)

#### 2. Sales & Product Performance
![Sales & Product Performance](powerbi/sales_product_performance.png)

#### 3. Customer Analytics
![Customer Analytics](powerbi/customer_analytics.png)

#### 4. Payment & Delivery Performance
![Payment & Delivery Performance](powerbi/payment_delivery_performance.png)