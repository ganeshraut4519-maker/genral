import pyodbc

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'database=project;'
    'server=DESKTOP-JM718LQ\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)
print('Connected to database...')
cursor = conn.cursor()
cursor.execute('select * from cust;')
data=cursor.fetchall()
for i in data:
    print(i)
cursor.close()
conn.close()

