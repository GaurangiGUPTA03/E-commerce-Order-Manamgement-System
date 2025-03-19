import mysql.connector

__cnx = None

def get_sql_connection():
    global __cnx
    if __cnx is None:
        __cnx = mysql.connector.connect(
            user='root', 
            password='sql1@',
            host='localhost',
            database='ecom'
        )
    return __cnx
