import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="localboy#24")
print(mydb,"connection is ok")