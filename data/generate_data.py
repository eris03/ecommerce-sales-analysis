"""
Generates realistic synthetic e-commerce transaction data for analysis.
Run this once to create the dataset: python data/generate_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(42)
random.seed(42)

CATEGORIES = {
    "Electronics":     ["Laptop", "Smartphone", "Tablet", "Headphones", "Smartwatch", "Camera", "Speaker"],
    "Clothing":        ["T-Shirt", "Jeans", "Dress", "Jacket", "Sneakers", "Formal Shirt", "Shorts"],
    "Home & Kitchen":  ["Blender", "Coffee Maker", "Air Fryer", "Vacuum Cleaner", "Cookware Set", "Bedsheet"],
    "Books":           ["Fiction Novel", "Self-Help Book", "Textbook", "Biography", "Comic Book"],
    "Sports":          ["Yoga Mat", "Dumbbells", "Running Shoes", "Cycling Helmet", "Resistance Bands"],
    "Beauty":          ["Moisturizer", "Lipstick", "Foundation", "Perfume", "Hair Dryer", "Sunscreen"],
}

PRICE_RANGE = {
    "Electronics":    (5000,  80000),
    "Clothing":       (299,   5000),
    "Home & Kitchen": (500,   15000),
    "Books":          (99,    1500),
    "Sports":         (299,   8000),
    "Beauty":         (199,   3000),
}

REGIONS   = ["North", "South", "East", "West", "Central"]
PAYMENTS  = ["Credit Card", "Debit Card", "UPI", "Net Banking", "Cash on Delivery", "EMI"]
CITY_MAP  = {
    "North":   ["Delhi", "Chandigarh", "Jaipur", "Lucknow", "Agra"],
    "South":   ["Bangalore", "Chennai", "Hyderabad", "Kochi", "Coimbatore"],
    "East":    ["Kolkata", "Bhubaneswar", "Patna", "Guwahati", "Ranchi"],
    "West":    ["Mumbai", "Pune", "Ahmedabad", "Surat", "Nagpur"],
    "Central": ["Bhopal", "Indore", "Nagpur", "Raipur", "Jabalpur"],
}

START_DATE = datetime(2023, 1, 1)
END_DATE   = datetime(2024, 12, 31)

N_CUSTOMERS = 3000
N_ORDERS    = 15000

def random_date(start, end):
    """Weighted toward weekends and festive months."""
    delta = (end - start).days
    day   = random.randint(0, delta)
    d     = start + timedelta(days=day)
    # Boost volume in Oct–Dec (festive season)
    if d.month in [10, 11, 12] and random.random() < 0.3:
        day = random.randint(0, delta)
        d   = start + timedelta(days=day)
    return d

def generate():
    customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, N_CUSTOMERS + 1)]
    customer_tier = {c: random.choices(["Bronze", "Silver", "Gold", "Platinum"],
                                        weights=[0.5, 0.3, 0.15, 0.05])[0]
                     for c in customer_ids}

    rows = []
    for i in range(1, N_ORDERS + 1):
        order_id    = f"ORD{str(i).zfill(6)}"
        customer    = random.choice(customer_ids)
        tier        = customer_tier[customer]
        order_date  = random_date(START_DATE, END_DATE)
        category    = random.choice(list(CATEGORIES.keys()))
        product     = random.choice(CATEGORIES[category])
        quantity    = random.choices([1, 2, 3, 4, 5], weights=[0.55, 0.25, 0.1, 0.06, 0.04])[0]
        base_price  = round(random.uniform(*PRICE_RANGE[category]), -1)

        # Higher tier = slightly higher discount
        discount_pct = random.choices([0, 5, 10, 15, 20, 25, 30],
                                       weights=[0.25, 0.2, 0.2, 0.15, 0.1, 0.06, 0.04])[0]
        if tier in ["Gold", "Platinum"]:
            discount_pct = min(discount_pct + 5, 35)

        discount_amt = round(base_price * discount_pct / 100, 2)
        final_price  = round((base_price - discount_amt) * quantity, 2)

        region   = random.choice(REGIONS)
        city     = random.choice(CITY_MAP[region])
        payment  = random.choices(PAYMENTS, weights=[0.25, 0.2, 0.3, 0.1, 0.1, 0.05])[0]

        # Simulate returns (~5%)
        is_returned = random.random() < 0.05

        # Rating 1–5, weighted toward positive
        rating = random.choices([1, 2, 3, 4, 5], weights=[0.03, 0.07, 0.15, 0.35, 0.4])[0]

        rows.append({
            "order_id":       order_id,
            "customer_id":    customer,
            "customer_tier":  tier,
            "order_date":     order_date.date(),
            "category":       category,
            "product":        product,
            "quantity":       quantity,
            "unit_price":     base_price,
            "discount_pct":   discount_pct,
            "discount_amt":   discount_amt,
            "total_revenue":  final_price,
            "region":         region,
            "city":           city,
            "payment_method": payment,
            "is_returned":    is_returned,
            "rating":         rating,
        })

    df = pd.DataFrame(rows)
    df["order_date"] = pd.to_datetime(df["order_date"])
    out_path = os.path.join(os.path.dirname(__file__), "orders.csv")
    df.to_csv(out_path, index=False)
    print(f"Generated {len(df):,} orders → {out_path}")
    return df

if __name__ == "__main__":
    generate()
