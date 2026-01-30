import mysql.connector
from datetime import datetime

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="nainawat090",
        database="customer_feedback",
        autocommit=True   # ⭐ IMPORTANT
    )

def insert_feedback(customer_id, feedback_text, source="API"):
    try:
        conn = get_db_connection()
        print("🧠 Connected DB:", conn.database)  # DEBUG LINE

        cursor = conn.cursor()

        query = """
        INSERT INTO feedback (customer_id, feedback_text, feedback_source, created_date)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (customer_id, feedback_text, source, datetime.now().date())
        )

        print("✅ Inserted feedback successfully")

        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        print("❌ MySQL Error:", err)

