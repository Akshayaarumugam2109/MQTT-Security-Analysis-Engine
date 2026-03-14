import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(BASE_DIR, "database", "security_monitor.db")


def update_risk_score(score):

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO risk_scores (score, timestamp)
        VALUES (?, ?)
    """, (
        score,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


# def update_risk_score(points):

#     conn = sqlite3.connect(DB)
#     cursor = conn.cursor()

#     cursor.execute("""
#     SELECT score
#     FROM risk_scores
#     ORDER BY timestamp DESC
#     LIMIT 1
#     """)

#     row = cursor.fetchone()

#     current_score = row[0] if row else 0

#     new_score = current_score + points

#     if new_score > 100:
#         new_score = 100

#     cursor.execute("""
#     INSERT INTO risk_scores (score,timestamp)
#     VALUES (?,?)
#     """,(new_score,datetime.now()))

#     conn.commit()
#     conn.close()

#     print("Updated Risk Score:", new_score)