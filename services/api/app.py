import os
from flask import Flask
from db_connector import Database  # Assuming you save the class in db.py

app = Flask(__name__)

# Initialize the DB instance with credentials (reading from environment variables is safest)
db = Database(
    dbname=os.getenv("DB_NAME", "app_database"),
    user=os.getenv("DB_USER", "app_user"),
    password=os.getenv("DB_PASS", "your_password"),
    host=os.getenv("DB_HOST", "127.0.0.1"),
    port=int(os.getenv("DB_PORT", 5433)),
)