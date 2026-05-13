import psycopg2

try:
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="pybank",
        user="postgres",
        password="postgres",
        port=5433
    )

    print("Conectado com sucesso!")

    conn.close()

except Exception as e:
    print("Erro:")
    print(e)
