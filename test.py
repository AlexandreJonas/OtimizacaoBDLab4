import mysql.connector


import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="fatec",
  database="otimizacao_lab4"
)

mycursor = mydb.cursor()

sql = "INSERT INTO test_table (name) VALUES (%s)"
val = ("John",)
mycursor.execute(sql, val)

mydb.commit()

print(mycursor.rowcount, "record inserted.")