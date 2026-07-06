import pandas as pd
import numpy as np

from db import conn


# Products

def get_products():

    query = """
    SELECT
        product_id,
        product_name,
        category,
        price,
        stock
    FROM products
    """

    return pd.read_sql(query, conn)


# Sales

def get_sales():

    query = """
    SELECT
        s.sale_id,
        p.product_name,
        p.category,
        s.quantity,
        s.total_amount,
        s.sale_date
    FROM sales s
    JOIN products p
    ON s.product_id = p.product_id
    """

    return pd.read_sql(query, conn)


# Dashboard

def dashboard_summary():

    products = get_products()
    sales = get_sales()

    inventory_value = 0

    if not products.empty:
        inventory_value = (
            products["price"] *
            products["stock"]
        ).sum()

    total_revenue = 0

    if not sales.empty:
        total_revenue = sales["total_amount"].sum()

    average_price = 0

    if not products.empty:
        average_price = np.mean(products["price"])

    average_stock = 0

    if not products.empty:
        average_stock = np.mean(products["stock"])

    return {
        "total_products": len(products),
        "inventory_value": float(inventory_value),
        "total_revenue": float(total_revenue),
        "average_price": float(average_price),
        "average_stock": float(average_stock)
    }


# Low Stock

def low_stock(limit=10):

    products = get_products()

    if products.empty:
        return products

    return products[
        products["stock"] <= limit
    ]


# Best Selling

def best_selling_products():

    sales = get_sales()

    if sales.empty:
        return pd.DataFrame()

    result = sales.groupby(
        "product_name",
        as_index=False
    )["quantity"].sum()

    return result.sort_values(
        by="quantity",
        ascending=False
    )


# Revenue

def revenue_by_product():

    sales = get_sales()

    if sales.empty:
        return pd.DataFrame()

    result = sales.groupby(
        "product_name",
        as_index=False
    )["total_amount"].sum()

    return result.sort_values(
        by="total_amount",
        ascending=False
    )


# Category

def category_sales():

    sales = get_sales()

    if sales.empty:
        return pd.DataFrame()

    result = sales.groupby(
        "category",
        as_index=False
    )["total_amount"].sum()

    return result.sort_values(
        by="total_amount",
        ascending=False
    )


# Daily Sales

def daily_sales():

    sales = get_sales()

    if sales.empty:
        return pd.DataFrame()

    sales["sale_date"] = pd.to_datetime(
        sales["sale_date"]
    )

    result = sales.groupby(
        sales["sale_date"].dt.date,
        as_index=False
    )["total_amount"].sum()

    result.columns = [
        "sale_date",
        "total_amount"
    ]

    return result


# Inventory

def inventory_by_category():

    products = get_products()

    if products.empty:
        return pd.DataFrame()

    result = products.groupby(
        "category",
        as_index=False
    )["stock"].sum()

    return result.sort_values(
        by="stock",
        ascending=False
    )


# Top Products

def top_products(limit=5):

    data = best_selling_products()

    if data.empty:
        return data

    return data.head(limit)
