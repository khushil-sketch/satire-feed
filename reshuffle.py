import psycopg
import os
from dotenv import load_dotenv

# load envrinment variables into runtime environment & fetch them 
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")


with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id,source_type 
            FROM posts

            """)
        rows = cur.fetchall()
