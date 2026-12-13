import psycopg2

conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="your_password",
    database="your_database"
)

print("Databaseconnected successfully")
print("connecting to PostgreSQL database...")
cur = conn.cursor()

