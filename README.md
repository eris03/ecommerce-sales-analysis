# E-Commerce Sales Analysis (2023–2024)

An end-to-end exploratory data analysis of a two-year e-commerce dataset covering **15,000 orders**, **3,000 customers**, and **6 product categories** across India.

## Key Insights

| Metric | Value |
|--------|-------|
| Total Revenue | ₹26+ Crore |
| Orders Analysed | 15,000 |
| Unique Customers | 3,000 |
| Avg Order Value | ₹17,500+ |
| YoY Revenue Growth | ~8% |
| Return Rate | ~5% |

## Analyses Covered

1. **Revenue Trends** — Monthly & quarterly trends, Year-over-Year comparison, day-of-week patterns
2. **Category Performance** — Revenue share, avg order value, rating vs price positioning
3. **Customer RFM Segmentation** — Recency, Frequency, Monetary scoring → Champions / Loyal / At Risk / Lost
4. **Regional Breakdown** — Revenue by region and top cities
5. **Discount Impact** — How discount depth affects order volume, revenue, and ratings
6. **Payment Method Preferences** — UPI vs cards vs COD breakdown
7. **Correlation Analysis** — Feature relationships heatmap
8. **Business Recommendations** — 8 actionable insights derived from the data

## Project Structure

```
ecommerce-sales-analysis/
├── data/
│   ├── generate_data.py      # Synthetic data generator
│   └── orders.csv            # Generated after first run
├── notebooks/
│   └── ecommerce_analysis.ipynb  # Main analysis notebook
├── src/
│   └── analysis.py           # Reusable analysis functions
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ecommerce-sales-analysis.git
cd ecommerce-sales-analysis

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate the dataset
python data/generate_data.py

# 5. Launch Jupyter and open the notebook
jupyter notebook notebooks/ecommerce_analysis.ipynb
```

## Visualisations

The notebook produces 7 publication-ready charts saved to `data/`:

- `monthly_revenue.png` — Revenue & order trend
- `yoy_revenue.png` — Year-over-year comparison
- `category_performance.png` — Category revenue + rating bubble chart
- `rfm_segments.png` — Customer segmentation pie + bar
- `rfm_scatter.png` — RFM space scatter plot
- `regional_analysis.png` — Regional KPI bars
- `discount_impact.png` — Discount band analysis
- `payment_analysis.png` — Payment method breakdown
- `correlation_heatmap.png` — Feature correlation matrix

## Skills Demonstrated

`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn` · `Jupyter Notebook` · `EDA` · `RFM Analysis` · `Data Visualisation` · `Business Insights`

## Data

Synthetic data generated via `data/generate_data.py` using realistic distributions for Indian e-commerce (price ranges in INR, cities, payment methods). No real customer data is used.

---

*Built as a data analyst portfolio project.*
