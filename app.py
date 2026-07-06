import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

import inventory
import supplier
import sales
import analytics
import reports


st.set_page_config(
    page_title="Smart Inventory Management",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Smart Inventory Management & Analytics System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Products",
        "Suppliers",
        "Sales",
        "Analytics",
        "Reports"
    ]
)


# Dashboard

if menu == "Dashboard":

    summary = analytics.dashboard_summary()

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Products",
            summary["total_products"]
        )

    with col2:

        st.metric(
            "Revenue",
            f"₹ {summary['total_revenue']:.2f}"
        )

    with col3:

        st.metric(
            "Inventory",
            f"₹ {summary['inventory_value']:.2f}"
        )

    with col4:

        st.metric(
            "Average Price",
            f"₹ {summary['average_price']:.2f}"
        )

    st.divider()

    st.subheader("Low Stock Products")

    low = analytics.low_stock()

    if low.empty:

        st.success("No Low Stock Products")

    else:

        st.dataframe(
            low,
            use_container_width=True
        )

    st.divider()

    st.subheader("Top Selling Products")

    top = analytics.top_products()

    if top.empty:

        st.info("No Sales Available")

    else:

        st.dataframe(
            top,
            use_container_width=True
        )


# Products

elif menu == "Products":

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Add",
            "View",
            "Search",
            "Update",
            "Delete"
        ]
    )

    with tab1:

        st.subheader("Add Product")

        product_name = st.text_input(
            "Product Name",
            key="add_product_name"
        )

        category = st.text_input(
            "Category"
            
        )

        price = st.number_input(
            "Price",
            min_value=0.0
        )

        stock = st.number_input(
            "Stock",
            min_value=0,
            step=1
        )

        supplier_data = inventory.get_suppliers()

        supplier_dict = {
            row[1]: row[0]
            for row in supplier_data
        }

        supplier_name = st.selectbox(
            "Supplier",
            list(supplier_dict.keys())
        )

        if st.button("Add Product"):

            status = inventory.add_product(
                product_name,
                category,
                price,
                stock,
                supplier_dict[supplier_name]
            )

            if status:

                st.success(
                    "Product Added Successfully"
                )

            else:

                st.error(
                    "Unable to Add Product"
                )

    with tab2:

        st.subheader("All Products")

        data = inventory.get_all_products()

        if data:

            df = pd.DataFrame(
                data,
                columns=[
                    "ID",
                    "Product",
                    "Category",
                    "Price",
                    "Stock",
                    "Supplier"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:

            st.warning(
                "No Products Found"
            )

    with tab3:

        st.subheader("Search Product")

        keyword = st.text_input(
            "Product Name",
            key="search_product"
        )

        if st.button("Search Product"):

            data = inventory.search_products(
                keyword
            )

            if data:

                df = pd.DataFrame(
                    data,
                    columns=[
                        "ID",
                        "Product",
                        "Category",
                        "Price",
                        "Stock",
                        "Supplier"
                    ]
                )

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:

                st.warning(
                    "Product Not Found"
                )
    with tab4:

        st.subheader("Update Product")

        products = inventory.get_all_products()

        if products:

            product_dict = {
                f"{row[1]} (ID: {row[0]})": row[0]
                for row in products
            }

            selected = st.selectbox(
                "Select Product",
                list(product_dict.keys())
            )

            product_id = product_dict[selected]

            product = inventory.get_product(product_id)

            if product:

                price = st.number_input(
                    "New Price",
                    min_value=0.0,
                    value=float(product[3])
                )

                stock = st.number_input(
                    "New Stock",
                    min_value=0,
                    value=int(product[4])
                )

                if st.button("Update Product"):

                    status = inventory.update_product(
                        product_id,
                        price,
                        stock
                    )

                    if status:

                        st.success(
                            "Product Updated Successfully"
                        )

                    else:

                        st.error(
                            "Unable to Update Product"
                        )

        else:

            st.warning("No Products Available")


    with tab5:

        st.subheader("Delete Product")

        products = inventory.get_all_products()

        if products:

            product_dict = {
                f"{row[1]} (ID: {row[0]})": row[0]
                for row in products
            }

            selected = st.selectbox(
                "Select Product",
                list(product_dict.keys()),
                key="delete_product"
            )

            if st.button("Delete Product"):

                status = inventory.delete_product(
                    product_dict[selected]
                )

                if status:

                    st.success(
                        "Product Deleted Successfully"
                    )

                else:

                    st.error(
                        "Unable to Delete Product"
                    )

        else:

            st.warning("No Products Available")


# Suppliers

elif menu == "Suppliers":

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Add",
            "View",
            "Search",
            "Update",
            "Delete"
        ]
    )

    with tab1:

        st.subheader("Add Supplier")

        supplier_name = st.text_input(
            "Supplier Name",
            key="add_supplier_name"
        )

        contact = st.text_input(
            "Contact Number",
            key="add_contact"
        )

        email = st.text_input(
            "Email",
            key="add_email"
        )

        city = st.text_input(
            "City",
            key="add_city"
        )

        if st.button("Add Supplier"):

            status = supplier.add_supplier(
                supplier_name,
                contact,
                email,
                city
            )

            if status:

                st.success(
                    "Supplier Added Successfully"
                )

            else:

                st.error(
                    "Unable to Add Supplier"
                )

    with tab2:

        st.subheader("All Suppliers")

        data = supplier.get_all_suppliers()

        if data:

            df = pd.DataFrame(
                data,
                columns=[
                    "ID",
                    "Supplier",
                    "Contact",
                    "Email",
                    "City"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        else:

            st.warning(
                "No Suppliers Found"
            )

    with tab3:

        st.subheader("Search Supplier")

        keyword = st.text_input(
            "Supplier Name",
            key="search_supplier"
        )

        if st.button("Search Supplier"):

            data = supplier.search_suppliers(
                keyword
            )

            if data:

                df = pd.DataFrame(
                    data,
                    columns=[
                        "ID",
                        "Supplier",
                        "Contact",
                        "Email",
                        "City"
                    ]
                )

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:

                st.warning(
                    "Supplier Not Found"
                )
    with tab4:

        st.subheader("Update Supplier")

        suppliers = supplier.get_all_suppliers()

        if suppliers:

            supplier_dict = {
                f"{row[1]} (ID: {row[0]})": row[0]
                for row in suppliers
            }

            selected = st.selectbox(
                "Select Supplier",
                list(supplier_dict.keys())
            )

            supplier_id = supplier_dict[selected]

            data = supplier.get_supplier(
                supplier_id
            )

            if data:

                contact = st.text_input(
                    "Contact Number",
                    value=data[2]
                )

                email = st.text_input(
                    "Email",
                    value=data[3]
                )

                city = st.text_input(
                    "City",
                    value=data[4]
                )

                if st.button("Update Supplier"):

                    status = supplier.update_supplier(
                        supplier_id,
                        contact,
                        email,
                        city
                    )

                    if status:

                        st.success(
                            "Supplier Updated Successfully"
                        )

                    else:

                        st.error(
                            "Unable to Update Supplier"
                        )

        else:

            st.warning("No Suppliers Available")


    with tab5:

        st.subheader("Delete Supplier")

        suppliers = supplier.get_all_suppliers()

        if suppliers:

            supplier_dict = {
                f"{row[1]} (ID: {row[0]})": row[0]
                for row in suppliers
            }

            selected = st.selectbox(
                "Select Supplier",
                list(supplier_dict.keys()),
                key="delete_supplier"
            )

            if st.button("Delete Supplier"):

                status = supplier.delete_supplier(
                    supplier_dict[selected]
                )

                if status:

                    st.success(
                        "Supplier Deleted Successfully"
                    )

                else:

                    st.error(
                        "Unable to Delete Supplier"
                    )

        else:

            st.warning("No Suppliers Available")


# Sales

elif menu == "Sales":

    st.subheader("Sell Product")

    products = sales.get_products()

    if products:

        product_dict = {
            row[1]: row[0]
            for row in products
        }

        product_name = st.selectbox(
            "Product",
            list(product_dict.keys())
        )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        if st.button("Sell Product"):

            status, message = sales.sell_product(
                product_dict[product_name],
                quantity
            )

            if status:

                st.success(message)

            else:

                st.error(message)

    else:

        st.warning("No Products Available")

    st.divider()

    st.subheader("Sales History")

    sales_data = sales.get_all_sales()

    if sales_data:

        df = pd.DataFrame(
            sales_data,
            columns=[
                "Sale ID",
                "Product",
                "Quantity",
                "Total Amount",
                "Sale Date"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.info("No Sales Available")
# Analytics

elif menu == "Analytics":

    st.subheader("Dashboard Analytics")

    summary = analytics.dashboard_summary()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total Products",
            summary["total_products"]
        )

        st.metric(
            "Inventory Value",
            f"₹ {summary['inventory_value']:.2f}"
        )

    with col2:

        st.metric(
            "Total Revenue",
            f"₹ {summary['total_revenue']:.2f}"
        )

        st.metric(
            "Average Price",
            f"₹ {summary['average_price']:.2f}"
        )

    st.divider()

    st.subheader("Low Stock Products")

    low = analytics.low_stock()

    if low.empty:

        st.success("No Low Stock Products")

    else:

        st.dataframe(
            low,
            use_container_width=True
        )

    st.divider()

    st.subheader("Revenue by Product")

    revenue = analytics.revenue_by_product()

    if not revenue.empty:

        st.dataframe(
            revenue,
            use_container_width=True
        )

        fig, ax = plt.subplots()

        ax.bar(
            revenue["product_name"],
            revenue["total_amount"]
        )

        ax.set_title("Revenue by Product")
        ax.set_xlabel("Product")
        ax.set_ylabel("Revenue")

        plt.xticks(rotation=45)

        st.pyplot(fig)

    else:

        st.info("No Revenue Data")

    st.divider()

    st.subheader("Best Selling Products")

    top = analytics.top_products()

    if not top.empty:

        st.dataframe(
            top,
            use_container_width=True
        )

        fig, ax = plt.subplots()

        ax.bar(
            top["product_name"],
            top["quantity"]
        )

        ax.set_title("Top Selling Products")
        ax.set_xlabel("Product")
        ax.set_ylabel("Quantity Sold")

        plt.xticks(rotation=45)

        st.pyplot(fig)

    else:

        st.info("No Sales Data")


# Reports

elif menu == "Reports":

    st.subheader("Inventory Report")

    inventory_df = reports.inventory_report()

    if not inventory_df.empty:

        st.dataframe(
            inventory_df,
            use_container_width=True
        )

        st.download_button(
            "Download Inventory CSV",
            inventory_df.to_csv(index=False).encode("utf-8"),
            "inventory_report.csv",
            "text/csv"
        )

    st.divider()

    st.subheader("Sales Report")

    sales_df = reports.sales_report()

    if not sales_df.empty:

        st.dataframe(
            sales_df,
            use_container_width=True
        )

        st.download_button(
            "Download Sales CSV",
            sales_df.to_csv(index=False).encode("utf-8"),
            "sales_report.csv",
            "text/csv"
        )

    st.divider()

    st.subheader("Supplier Report")

    supplier_df = reports.supplier_report()

    if not supplier_df.empty:

        st.dataframe(
            supplier_df,
            use_container_width=True
        )

        st.download_button(
            "Download Supplier CSV",
            supplier_df.to_csv(index=False).encode("utf-8"),
            "supplier_report.csv",
            "text/csv"
        )
