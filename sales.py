from db import conn, cursor


# Products

def get_products():

    query = """
    SELECT
        product_id,
        product_name
    FROM products
    ORDER BY product_name
    """

    cursor.execute(query)

    return cursor.fetchall()


def get_product_details(product_id):

    query = """
    SELECT
        product_name,
        price,
        stock
    FROM products
    WHERE product_id=%s
    """

    cursor.execute(query, (product_id,))

    return cursor.fetchone()


# Sales

def sell_product(product_id, quantity):

    product = get_product_details(product_id)

    if product is None:
        return False, "Product not found"

    product_name, price, stock = product

    if quantity <= 0:
        return False, "Invalid quantity"

    if stock < quantity:
        return False, "Not enough stock"

    total_amount = price * quantity

    try:

        sale_query = """
        INSERT INTO sales
        (product_id, quantity, total_amount)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            sale_query,
            (
                product_id,
                quantity,
                total_amount
            )
        )

        stock_query = """
        UPDATE products
        SET stock = stock - %s
        WHERE product_id = %s
        """

        cursor.execute(
            stock_query,
            (
                quantity,
                product_id
            )
        )

        conn.commit()

        return True, "Sale completed"

    except Exception:

        conn.rollback()

        return False, "Sale failed"


def get_all_sales():

    query = """
    SELECT
        s.sale_id,
        p.product_name,
        s.quantity,
        s.total_amount,
        s.sale_date
    FROM sales s
    JOIN products p
    ON s.product_id = p.product_id
    ORDER BY s.sale_date DESC
    """

    cursor.execute(query)

    return cursor.fetchall()


# Revenue

def total_revenue():

    query = """
    SELECT
    IFNULL(SUM(total_amount),0)
    FROM sales
    """

    cursor.execute(query)

    return cursor.fetchone()[0]

def total_sales():

    query = """
    SELECT COUNT(*)
    FROM sales
    """

    cursor.execute(query)

    return cursor.fetchone()[0]


# Recent Sales

def recent_sales(limit=10):

    query = """
    SELECT
        s.sale_id,
        p.product_name,
        s.quantity,
        s.total_amount,
        s.sale_date
    FROM sales s
    JOIN products p
    ON s.product_id = p.product_id
    ORDER BY s.sale_date DESC
    LIMIT %s
    """

    cursor.execute(query, (limit,))

    return cursor.fetchall()
