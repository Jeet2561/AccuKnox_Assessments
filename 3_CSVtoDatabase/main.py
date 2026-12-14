import sqlite3
import pandas as pd

df = pd.read_csv('users.csv')

conn = sqlite3.connect('user_info.db')

df.to_sql('users', conn, if_exists='replace', index=False)

conn.close()

print("Data successfully inserted into SQLite!")
