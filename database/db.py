import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

db_config = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
    "port": os.getenv("DB_PORT")
}


def db_connection():
    try:
        conn = mysql.connector.connect(**db_config)

        print("db connection successfully")

        return conn

    except Exception as e:

        print(
            "db connection error:",
            e
        )

        return None