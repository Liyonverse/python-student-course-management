from config.database import get_connection
from models.student import Student

conn = get_connection()

print("Connected Successfuly...")

conn.close()

