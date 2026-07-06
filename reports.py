import pandas as pd

from db import conn


# Inventory

def inventory_report():

    query = """
    SELECT
        p.product_id,
        p.product_name,
        p.category,
        p.price,
        p.stock,
        s.supplier_name,
        s.contact_number,
        s.city
    FROM products p
    JOIN suppliers s
    ON p.supplier_id = s.supplier_id
    ORDER BY p.product_name
    """

    return pd.read_sql(query, conn)


# Sales

def sales_report():

    query = """
    SELECT
        sa.sale_id,
        p.product_name,
        p.category,
        sa.quantity,
        sa.total_amount,
        sa.sale_date
    FROM sales sa
    JOIN products p
    ON sa.product_id = p.product_id
    ORDER BY sa.sale_date DESC
    """

    return pd.read_sql(query, conn)


# Suppliers

def supplier_report():

    query = """
    SELECT
        supplier_id,
        supplier_name,
        contact_number,
        email,
        city
    FROM suppliers
    ORDER BY supplier_name
    """

    return pd.read_sql(query, conn)


# Export Inventory

def export_inventory():

    data = inventory_report()

    file_name = "inventory_report.csv"

    data.to_csv(
        file_name,
        index=False
    )

    return file_name


# Export Sales

def export_sales():

    data = sales_report()

    file_name = "sales_report.csv"

    data.to_csv(
        file_name,
        index=False
    )

    return file_name


# Export Suppliers

def export_suppliers():

    data = supplier_report()

    file_name = "supplier_report.csv"

    data.to_csv(
        file_name,
        index=False
    )

    return file_name
