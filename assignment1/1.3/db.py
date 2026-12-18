import sqlite3
import json
import re
import os
from file import read_csv_file,file_path

data, cols = list(read_csv_file().values())

def connect_to_db():
    try:
        return sqlite3.connect('customers.db')
    
    except sqlite3.Error as e:
        print(e)
        return None

def validate_cols():
    final_cols=[]
    validated_cols=[]
    global cols
    for col in cols:
        if not re.match(r'^[a-zA-Z0-9_ ]+',col):
            raise ValueError(f'Invalid column name: {col}')
        validated_cols.append(f'"{col}"')
        if re.fullmatch(r'customer\s*id',col,re.IGNORECASE):
            final_cols.append(f'"{col}" TEXT PRIMARY KEY')
        else:
            final_cols.append(f'"{col}" TEXT')
    return final_cols,validated_cols

def insert_data_into_db():
    try:
        global data
        column_with_type,validated_cols=validate_cols()
        conn = connect_to_db()
        cursor = conn.cursor()
        query=f'CREATE TABLE IF NOT EXISTS customers ({", ".join(column_with_type)})'
        cursor.execute(query)
        
        insert_query='INSERT OR IGNORE INTO customers ({attr}) VALUES ({placeholders})'.format(
                attr=', '.join(validated_cols),
                placeholders=', '.join(['?'] * len(cols))
        )
        rows= (tuple(customer.get(col) for col in cols) for customer in data)
        cursor.executemany(insert_query,rows)
        
        conn.commit()
        conn.close()
        return 1
    except sqlite3.Error as e:
        print(e)
        
def fetch_data_from_db():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM customers')
        rows = cursor.fetchall()
        conn.close()
        return rows
    except sqlite3.Error as e:
        print(e)
        return []