import mysql.connector
import timeit

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="fatec",
  database="otimizacao_lab4"
)

def hardcoded():
    mycursor = mydb.cursor()

    for i in range(10):

        sql = "SELECT * FROM test_table WHERE id = %s"
        sql_val = str(i)
        mycursor.execute(sql, (sql_val,))

        resultado = mycursor.fetchone()

        if resultado:
            print("Registro encontrado:")
            print(resultado)
        else:
            print("Nenhum registro encontrado.")

def softcoded():
    mycursor = mydb.cursor()
    sql = "SELECT * FROM test_table WHERE id = %s"

    for i in range(10):
        sql_val = str(i)
        mycursor.execute(sql, (sql_val,))

        resultado = mycursor.fetchone()

        if resultado:
            print("Registro encontrado:")
            print(resultado)
        else:
            print("Nenhum registro encontrado.")


start_hard = timeit.default_timer()
hardcoded()
end_hard = timeit.default_timer()

start_soft = timeit.default_timer()
softcoded()
end_soft = timeit.default_timer()


print()
print(f"Elapsed Hardcoded: {round((end_hard - start_hard ) * 1e6, 3)} µs")
print(f"Elapsed Softcoded: {round((end_soft - start_soft ) * 1e6, 3)} µs")