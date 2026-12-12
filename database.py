import psycopg2

conn = psycopg2.connect(
    host="localhost",
    user="postgres",
    password="your_password",
    database="your_database"
)

print("Database connected successfully")

