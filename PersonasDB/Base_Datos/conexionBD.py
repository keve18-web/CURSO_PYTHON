import os
import mysql.connector
from mysql.connector import pooling
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

dbconfig = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

pool = pooling.MySQLConnectionPool(
    pool_name="mysql_pool",
    pool_size=int(os.getenv("DB_POOL_SIZE", 5)),
    pool_reset_session=True,
    **dbconfig
)


def get_connection():
    return pool.get_connection()
