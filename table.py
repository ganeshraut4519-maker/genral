import psycopg2
conn=psycopg2.connect(host="localhost",user="postgres",password="12345678",port="5432")
print("database connected")
conn.autocommit=True
cur=conn.cursor()


