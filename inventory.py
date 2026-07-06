from db import conn, cursor


# Products

def add_product(product_name, category, price, stock, supplier_id):

    query = """
    INSERT INTO products
    (product_name, category, price, stock, supplier_id)
    VALUES (%s, %s, %s, %s, %s)
    """

    try:

        cursor.execute(
            query,
            (
                product_name,
                category,
                price,
                stock,
                supplier_id
            )
        )

        conn.commit()

        return True

    except Exception:

        return False


def get_all_products():

    query = """
    SELECT
        p.product_id,
        p.product_name,
        p.category,
        p.price,
        p.stock,
        s.supplier_name
    FROM products p
    JOIN suppliers s
    ON p.supplier_id = s.supplier_id
    ORDER BY p.product_name
    """

    cursor.execute(query)

    return cursor.fetchall()


def search_products(keyword):

    query = """
    SELECT
        p.product_id,
        p.product_name,
        p.category,
        p.price,
        p.stock,
        s.supplier_name
    FROM products p
    JOIN suppliers s
    ON p.supplier_id = s.supplier_id
    WHERE p.product_name LIKE %s
    ORDER BY p.product_name
    """

    cursor.execute(query, ("%" + keyword + "%",))

    return cursor.fetchall()


def get_product(product_id):

    query = """
    SELECT *
    FROM products
    WHERE product_id=%s
    """

    cursor.execute(query, (product_id,))

    return cursor.fetchone()


def update_product(product_id, price, stock):

    query = """
    UPDATE products
    SET
        price=%s,
        stock=%s
    WHERE product_id=%s
    """

    cursor.execute(
        query,
        (
            price,
            stock,
            product_id
        )
    )

    conn.commit()

    return cursor.rowcount > 0


def delete_product(product_id):

    query = """
    DELETE FROM products
    WHERE product_id=%s
    """

    cursor.execute(query, (product_id,))

    conn.commit()

    return cursor.rowcount > 0


# Supplier

def get_suppliers():

    query = """
    SELECT
        supplier_id,
        supplier_name
    FROM suppliers
    ORDER BY supplier_name
    """

    cursor.execute(query)

    return cursor.fetchall()


# Stock

def update_stock(product_id, quantity):

    query = """
    UPDATE products
    SET stock = stock - %s
    WHERE product_id = %s
    """

    cursor.execute(
        query,
        (
            quantity,
            product_id
        )
    )

    conn.commit()


def get_stock(product_id):

    query = """
    SELECT stock
    FROM products
    WHERE product_id=%s
    """

    cursor.execute(query, (product_id,))

    data = cursor.fetchone()

    if data:

        return data[0]

    return 0
