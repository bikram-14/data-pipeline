"""MySQL helpers. Passwords come from the .env file, never from code.

Run one SQL file:   python -m utils.db_utils sql/ddl/create_tables.sql
"""
import os
import sys

import mysql.connector
from dotenv import load_dotenv

from utils.config_loader import PROJECT_ROOT

load_dotenv(PROJECT_ROOT / ".env")


def get_connection():
    return mysql.connector.connect(
        host=os.environ.get("MYSQL_HOST", "localhost"),
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
    )


def split_statements(text):
    """Split a .sql text into statements (one per ';')."""
    return [s.strip() for s in text.split(";") if s.strip()]


def run_sql_file(path):
    with open(path, encoding="utf-8") as f:
        statements = split_statements(f.read())
    conn = get_connection()
    cursor = conn.cursor()
    for statement in statements:
        cursor.execute(statement)
    conn.commit()
    conn.close()
    print(f"{len(statements)} statements executed from {path}")


if __name__ == "__main__":
    run_sql_file(sys.argv[1])
