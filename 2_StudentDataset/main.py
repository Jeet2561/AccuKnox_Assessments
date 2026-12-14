
from fastapi import FastAPI
from fastapi.responses import FileResponse
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import sqlite3

app = FastAPI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "student_scores.db")


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/students")
def get_students():
    conn = get_connection()

    try:
        df = pd.read_sql_query("SELECT * FROM student_scores",conn)
        print(df.columns.tolist())

        avg = df['scores'].mean()

        return{
            "students": df.to_dict(orient="records"),
            "average_score": avg,
            "chart": "viz.png"
        }


    finally:
        conn.close()


@app.get("/barchart")
def get_viz():

    conn = get_connection()

    try:
        df = pd.read_sql_query(
            "SELECT * FROM student_scores", conn
        )

        plt.figure(figsize=(10, 5))

        plt.bar(df['name'], df['scores'])

        plt.xlabel("Students")
        plt.ylabel("Scores")
        plt.title("Student Scores")

        plt.tight_layout()

        plt.savefig("viz.png")
        plt.close()

        return FileResponse("viz.png", media_type="image/png")

    finally:
        conn.close()