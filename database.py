import sqlite3
import os

def create_connection(db_file="phonepe_insights.db"):
    """Create a database connection to the SQLite database specified by db_file."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_tables(conn):
    """Create tables for the PhonePe Pulse data."""
    cursor = conn.cursor()
    
    # Aggregated Tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aggregated_transaction (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Transaction_Type TEXT,
        Transaction_Count INTEGER,
        Transaction_Amount REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aggregated_user (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Registered_Users INTEGER,
        App_Opens INTEGER,
        Brand TEXT,
        Brand_Count INTEGER,
        Brand_Percentage REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aggregated_insurance (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Insurance_Type TEXT,
        Insurance_Count INTEGER,
        Insurance_Amount REAL
    )
    """)
    
    # Map Tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS map_map (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        District TEXT,
        Count INTEGER,
        Amount REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS map_user (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        District TEXT,
        Registered_Users INTEGER,
        App_Opens INTEGER
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS map_insurance (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        District TEXT,
        Count INTEGER,
        Amount REAL
    )
    """)
    
    # Top Tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS top_map (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Entity_Name TEXT,
        Type TEXT, -- District or Pincode
        Count INTEGER,
        Amount REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS top_user (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Entity_Name TEXT,
        Type TEXT, -- District or Pincode
        Registered_Users INTEGER
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS top_insurance (
        State TEXT,
        Year INTEGER,
        Quarter INTEGER,
        Entity_Name TEXT,
        Type TEXT, -- District or Pincode
        Count INTEGER,
        Amount REAL
    )
    """)
    
    conn.commit()

if __name__ == "__main__":
    conn = create_connection()
    if conn:
        create_tables(conn)
        conn.close()
        print("Database and tables created successfully.")
