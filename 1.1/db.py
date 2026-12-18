import sqlite3
import re
from API import get_data_from_api

data=get_data_from_api()
doc=data["books_info"]
attr=data["attributes"]

def attr_val():
    for col in attr:
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', col):
            raise ValueError(f"Invalid column name: {col}")
            
    columns= ', '.join([f'"{col}"' for col in attr])
    return columns

def create_connection():
    try:
        conn = sqlite3.connect('books_store.db')
        return conn
    except sqlite3.Error as e:
        print(e)
        return None

def create_table():
    try:
        columns=attr_val()
        conn=create_connection()
        cursor = conn.cursor()
        query = f'CREATE TABLE IF NOT EXISTS books ({columns})'
        cursor.execute(query)
        conn.commit()
        conn.close()
        print("Table created successfully!")
    except ValueError as e:
        print(e)
        return
    
def insert_data():
    try:
        conn=create_connection()
        cursor = conn.cursor()
        columns=attr_val()
        placeholders = ', '.join(['?' for _ in attr])
        insert_query = f'INSERT INTO books ({columns}) VALUES ({placeholders})'
        
        rows = (tuple(format_val(book.get(col)) for col in attr) for book in doc)        
        cursor.executemany(insert_query, rows)
        
        conn.commit()
        conn.close()
        print("Data inserted successfully!")
    except ValueError as e:
        print(e)
        return
    
def get_books():
    try:
        conn=create_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM books')
        rows = cursor.fetchall()
        conn.close()
        return rows
    except sqlite3.Error as e:
        print(e)
        return []
    
def format_val(val):
    if isinstance(val, list):
        return ", ".join(str(v) for v in val)
    elif val is None:
        return 'NULL'
    return val
    
