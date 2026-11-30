# handling storing and retrieving data

import sqlite3

#getting a connection from the databse 
def get_connection():
    #con to a database is opened, function= connect(filename)
    conn = sqlite3.connect("banking.db")
    return conn #returns con back to whoever called func

def create_table():
    conn = get_connection()

    #executes SQL commands
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT NOT NULL,
        balance REAL NOT NULL DEFAULT 0
        )




    """)

    #saving changes
    conn.commit()

    #closing connection
    conn.close()

def create_transactions_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account_id INTEGER NOT NULL,
        transaction_type TEXT NOT NULL,
        amount REAL NOT NULL
    )    
        
    """)
    conn.commit()
    conn.close()
