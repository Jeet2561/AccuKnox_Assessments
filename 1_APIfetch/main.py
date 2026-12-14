from fastapi import FastAPI
import pandas as pd
import os
import sqlite3

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "Books.db")


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/books")
def get_books():
    conn = get_connection()

    try:
        df = pd.read_sql_query("SELECT * FROM books_dataset",conn)
        return{
            "Books" : df.to_dict(orient = "records")
        }

    finally:
        conn.close()
