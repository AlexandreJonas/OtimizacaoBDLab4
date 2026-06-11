import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="fatec",
  database="otimizacao_lab4"
)

mycursor = mydb.cursor()

sql = "INSERT INTO test_table (name) VALUES (%s)"

for i in range(100000):
    str_val = ("John" + str(i),)
    mycursor.execute(sql, str_val)
    mydb.commit()
    print(i)
    print(mycursor.rowcount, "record inserted.")