"""
Core analysis functions used by the notebook.
"""

import pandas as pd
import numpy as np


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["order_date"])
    df["year"]        = df["order_date"].dt.year
    df["month"]       = df["order_date"].dt.month
    df["month_name"]  = df["order_date"].dt.strftime("%b")
    df["quarter"]     = df["order_date"].dt.quarter
    df["day_of_week"] = df["order_date"].dt.day_name()
    df["week"]        = df["order_date"].dt.isocalendar().week.astype(int)
    return df


def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    df["year_month"] = df["order_date"].dt.to_period("M")
    monthly = (
        df[~df["is_returned"]]
        .groupby("year_month")
        .agg(
            revenue=("total_revenue", "sum"),
            orders=("order_id", "nunique"),
            customers=("customer_id", "nunique"),
        )
        .reset_index()
    )
    monthly["year_month"] = monthly["year_month"].astype(str)
    monthly["avg_order_value"] = monthly["revenue"] / monthly["orders"]
    monthly["mom_growth"] = monthly["revenue"].pct_change() * 100
    return monthly


def rfm_segmentation(df: pd.DataFrame, snapshot_date=None) -> pd.DataFrame:
    if snapshot_date is None:
        snapshot_date = df["order_date"].max() + pd.Timedelta(days=1)

    active = df[~df["is_returned"]]
    rfm = (
        active.groupby("customer_id")
        .agg(
            last_order=("order_date", "max"),
            frequency=("order_id", "nunique"),
            monetary=("total_revenue", "sum"),
        )
        .reset_index()
    )
    rfm["recency"] = (snapshot_date - rfm["last_order"]).dt.days

    # Score 1–4 (4 is best)
    rfm["R"] = pd.qcut(rfm["recency"],   q=4, labels=[4, 3, 2, 1]).astype(int)
    rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), q=4, labels=[1, 2, 3, 4]).astype(int)
    rfm["M"] = pd.qcut(rfm["monetary"],  q=4, labels=[1, 2, 3, 4]).astype(int)
    rfm["rfm_score"] = rfm["R"] + rfm["F"] + rfm["M"]

    def segment(score):
        if score >= 10:
            return "Champions"
        elif score >= 8:
            return "Loyal Customers"
        elif score >= 6:
            return "Potential Loyalists"
        elif score >= 4:
            return "At Risk"
        else:
            return "Lost"

    rfm["segment"] = rfm["rfm_score"].apply(segment)
    return rfm


def category_performance(df: pd.DataFrame) -> pd.DataFrame:
    active = df[~df["is_returned"]]
    perf = (
        active.groupby("category")
        .agg(
            total_revenue=("total_revenue", "sum"),
            total_orders=("order_id", "nunique"),
            avg_order_value=("total_revenue", "mean"),
            avg_discount=("discount_pct", "mean"),
            avg_rating=("rating", "mean"),
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )
    perf["revenue_share"] = perf["total_revenue"] / perf["total_revenue"].sum() * 100
    return perf


def regional_analysis(df: pd.DataFrame) -> pd.DataFrame:
    active = df[~df["is_returned"]]
    regional = (
        active.groupby("region")
        .agg(
            revenue=("total_revenue", "sum"),
            orders=("order_id", "nunique"),
            customers=("customer_id", "nunique"),
            avg_order_value=("total_revenue", "mean"),
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )
    return regional


def discount_impact(df: pd.DataFrame) -> pd.DataFrame:
    active = df[~df["is_returned"]]
    bins   = [0, 5, 10, 15, 20, 25, 35]
    labels = ["0–5%", "5–10%", "10–15%", "15–20%", "20–25%", "25–35%"]
    active = active.copy()
    active["discount_band"] = pd.cut(active["discount_pct"], bins=bins, labels=labels, right=True)
    impact = (
        active.groupby("discount_band", observed=True)
        .agg(
            orders=("order_id", "nunique"),
            revenue=("total_revenue", "sum"),
            avg_rating=("rating", "mean"),
        )
        .reset_index()
    )
    return impact
