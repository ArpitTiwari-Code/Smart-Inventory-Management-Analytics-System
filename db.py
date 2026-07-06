import mysql.connector


def connect_db():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="inventory_system"
    )

    return connection


conn = connect_db()
cursor = conn.cursor()
