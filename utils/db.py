import sqlite3
import pandas as pd
import os

DB_PATH = "recruitment.db"
CSV_PATH = os.path.join("data", "recruitment_data.csv")

def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def initialize_db():
    """Loads CSV data into SQLite if the table doesn't exist."""
    if not os.path.exists(CSV_PATH):
        print(f"Error: {CSV_PATH} not found.")
        return

    conn = get_connection()
    # Check if table exists
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='recruitment'")
    if not cursor.fetchone():
        print("Initializing database from CSV...")
        df = pd.read_csv(CSV_PATH)
        # Clean columns: training_hours to int, target to int, etc.
        df['target'] = df['target'].astype(int)
        df.to_sql("recruitment", conn, index=False)
        print("Database initialized.")
    conn.close()

def query_db(query, params=()):
    """Executes a query and returns a DataFrame."""
    conn = get_connection()
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def get_kpis():
    """Returns key metrics for the Overview page."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Total candidates
    cursor.execute("SELECT COUNT(*) FROM recruitment")
    total_candidates = cursor.fetchone()[0]
    
    # Avg training hours (simulation for avg experience if column 'experience' is messy)
    cursor.execute("SELECT AVG(training_hours) FROM recruitment")
    avg_training = round(cursor.fetchone()[0], 1)
    
    # Top City
    cursor.execute("SELECT city, COUNT(*) as count FROM recruitment GROUP BY city ORDER BY count DESC LIMIT 1")
    top_city = cursor.fetchone()[0]
    
    # Enrollment Rate (Candidates with intent to change)
    cursor.execute("SELECT AVG(target) FROM recruitment")
    enrollment_rate = round(cursor.fetchone()[0] * 100, 1)
    
    conn.close()
    return {
        "total_candidates": total_candidates,
        "avg_training_hours": avg_training,
        "top_city": top_city,
        "enrollment_rate": enrollment_rate
    }
