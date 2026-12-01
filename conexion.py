
import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()


def conectar():
    try:
        conexion = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
    use_pure=True

        )

        if conexion.is_connected():
            return conexion

    except Error as error:
        print("Error al conectar con MySQL:", error)

    return None


if __name__ == "__main__":
    conexion = conectar()

    if conexion:
        print("¡Conexión con Recursos Humanos exitosa!")
        conexion.close()
    else:
        print("No se pudo conectar con la base de datos.")
