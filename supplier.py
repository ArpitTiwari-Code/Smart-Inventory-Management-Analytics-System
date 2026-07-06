from db import conn, cursor


# Suppliers

def add_supplier(supplier_name, contact_number, email, city):

    query = """
    INSERT INTO suppliers
    (supplier_name, contact_number, email, city)
    VALUES (%s, %s, %s, %s)
    """

    try:

        cursor.execute(
            query,
            (
                supplier_name,
                contact_number,
                email,
                city
            )
        )

        conn.commit()

        return True

    except Exception:

        return False


def get_all_suppliers():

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

    cursor.execute(query)

    return cursor.fetchall()


def search_suppliers(keyword):

    query = """
    SELECT
        supplier_id,
        supplier_name,
        contact_number,
        email,
        city
    FROM suppliers
    WHERE supplier_name LIKE %s
    ORDER BY supplier_name
    """

    cursor.execute(query, ("%" + keyword + "%",))

    return cursor.fetchall()


def get_supplier(supplier_id):

    query = """
    SELECT *
    FROM suppliers
    WHERE supplier_id=%s
    """

    cursor.execute(query, (supplier_id,))

    return cursor.fetchone()


def update_supplier(
    supplier_id,
    contact_number,
    email,
    city
):

    query = """
    UPDATE suppliers
    SET
        contact_number=%s,
        email=%s,
        city=%s
    WHERE supplier_id=%s
    """

    cursor.execute(
        query,
        (
            contact_number,
            email,
            city,
            supplier_id
        )
    )

    conn.commit()

    return cursor.rowcount > 0


def delete_supplier(supplier_id):

    query = """
    DELETE FROM suppliers
    WHERE supplier_id=%s
    """

    cursor.execute(query, (supplier_id,))

    conn.commit()

    return cursor.rowcount > 0


# Dropdown

def supplier_list():

    query = """
    SELECT
        supplier_id,
        supplier_name
    FROM suppliers
    ORDER BY supplier_name
    """

    cursor.execute(query)

    return cursor.fetchall()
