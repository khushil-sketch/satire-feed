
## Sample Supabase Code ############################################################
# file: main.py

import psycopg
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Fetch variables
DATABASE_URL = os.getenv("DATABASE_URL")

# Connect to the database
connection = psycopg.connect(DATABASE_URL)

cur = connection.cursor()

cur.execute("SELECT version()")

first_row = cur.fetchone()
print(first_row[0])  # Print the PostgreSQL version

connection.close()