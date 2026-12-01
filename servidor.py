
import socket
import json
from datetime import date
from conexion import conectar

HOST = "127.0.0.1"
PUERTO = 5000


# Obtener el siguiente identificador disponible
def siguiente_id(cursor, tabla, campo):
    consulta = f"""
        SELECT COALESCE(MAX({campo}), 0) + 1 AS nuevo_id
        FROM {tabla}
    """
    cursor.execute(consulta)
    return cursor.fetchone()["nuevo_id"]


# Registrar país
def registrar_pais(cursor, datos):
    identificador = siguiente_id(cursor, "PAISES", "pais_ID")

    cursor.execute(
        """
        INSERT INTO PAISES (pais_ID, pais_nombre)
        VALUES (%s, %s)
        """,
        (identificador, datos["nombre"])
    )

    return identificador


# Registrar ciudad
def registrar_ciudad(cursor, datos):
    identificador = siguiente_id(cursor, "CIUDADES", "ciud_ID")

    cursor.execute(
        """
        INSERT INTO CIUDADES
        (ciud_ID, ciud_pais_ID, ciud_nombre)
        VALUES (%s, %s, %s)
        """,
        (identificador, datos["pais_ID"], datos["nombre"])
    )

    return identificador


# Registrar localización
def registrar_localizacion(cursor, datos):
    identificador = siguiente_id(
        cursor, "LOCALIZACIONES", "localiz_ID"
    )

    cursor.execute(
        """
        INSERT INTO LOCALIZACIONES
        (localiz_ID, localiz_ciudad_ID, localiz_direccion)
        VALUES (%s, %s, %s)
        """,
        (
            identificador,
            datos["ciudad_ID"],
            datos["direccion"]
        )
    )

    return identificador


# Registrar departamento
def registrar_departamento(cursor, datos):
    identificador = siguiente_id(
        cursor, "DEPARTAMENTOS", "dpto_ID"
    )

    cursor.execute(
        """
        INSERT INTO DEPARTAMENTOS
        (dpto_ID, dpto_nombre, dpto_localiz_ID)
        VALUES (%s, %s, %s)
        """,
        (
            identificador,
            datos["nombre"],
            datos["localizacion_ID"]
        )
    )

    return identificador


# Registrar cargo
def registrar_cargo(cursor, datos):
    identificador = siguiente_id(cursor, "CARGOS", "cargo_ID")

    cursor.execute(
        """
        INSERT INTO CARGOS
        (cargo_ID, cargo_nombre,
         cargo_sueldo_minimo, cargo_sueldo_maximo)
        VALUES (%s, %s, %s, %s)
        """,
        (
            identificador,
            datos["nombre"],
            datos.get("sueldo_minimo"),
            datos.get("sueldo_maximo")
        )
    )

    return identificador


# Registrar empleado
def registrar_empleado(cursor, datos):
    identificador = siguiente_id(
        cursor, "EMPLEADOS", "empl_ID"
    )

    cursor.execute(
        """
        INSERT INTO EMPLEADOS (
            empl_ID,
            empl_primer_nombre,
            empl_segundo_nombre,
            empl_email,
            empl_fecha_nac,
            empl_sueldo,
            empl_comision,
            empl_cargo_ID,
            empl_Gerente_ID,
            empl_dpto_ID,
            empl_localiz_ID,
            empl_eliminado
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 0)
        """,
        (
            identificador,
            datos["primer_nombre"],
            datos.get("segundo_nombre"),
            datos.get("email"),
            datos.get("fecha_nacimiento"),
            datos.get("sueldo"),
            datos.get("comision"),
            datos.get("cargo_ID"),
            datos.get("gerente_ID"),
            datos.get("departamento_ID"),
            datos["localizacion_ID"]
        )
    )

    return identificador


# Consultar empleado
def consultar_empleado(cursor, datos):
    cursor.execute(
        """
        SELECT
            e.empl_ID,
            e.empl_primer_nombre,
            e.empl_segundo_nombre,
            e.empl_email,
            e.empl_fecha_nac,
            e.empl_sueldo,
            e.empl_comision,
            e.empl_cargo_ID,
            e.empl_Gerente_ID,
            e.empl_dpto_ID,
            e.empl_localiz_ID,
            e.empl_eliminado,
            l.localiz_direccion,
            c.ciud_nombre
        FROM EMPLEADOS e
        LEFT JOIN LOCALIZACIONES l
            ON e.empl_localiz_ID = l.localiz_ID
        LEFT JOIN CIUDADES c
            ON l.localiz_ciudad_ID = c.ciud_ID
        WHERE e.empl_ID = %s
        """,
        (datos["empleado_ID"],)
    )

    return cursor.fetchone()


# Actualizar dirección y ciudad
def actualizar_direccion(cursor, datos):
    empleado_id = datos["empleado_ID"]

    cursor.execute(
        """
        SELECT empl_ID
        FROM EMPLEADOS
        WHERE empl_ID = %s
        AND empl_eliminado = 0
        """,
        (empleado_id,)
    )

    if cursor.fetchone() is None:
        raise ValueError("Empleado inexistente o retirado.")

    # Crear una nueva localización para no modificar
    # la ubicación que puedan compartir otros empleados.
    localizacion_id = siguiente_id(
        cursor, "LOCALIZACIONES", "localiz_ID"
    )

    cursor.execute(
        """
        INSERT INTO LOCALIZACIONES
        (localiz_ID, localiz_ciudad_ID, localiz_direccion)
        VALUES (%s, %s, %s)
        """,
        (
            localizacion_id,
            datos["ciudad_ID"],
            datos["direccion"]
        )
    )

    cursor.execute(
        """
        UPDATE EMPLEADOS
        SET empl_localiz_ID = %s
        WHERE empl_ID = %s
        """,
        (localizacion_id, empleado_id)
    )

    return localizacion_id


# Retirar empleado y guardar su información en HISTORICO
def retirar_empleado(cursor, datos):
    empleado_id = datos["empleado_ID"]

    cursor.execute(
        """
        SELECT empl_cargo_ID, empl_dpto_ID
        FROM EMPLEADOS
        WHERE empl_ID = %s
        AND empl_eliminado = 0
        """,
        (empleado_id,)
    )

    empleado = cursor.fetchone()

    if empleado is None:
        raise ValueError("Empleado inexistente o ya retirado.")

    cargo_id = empleado["empl_cargo_ID"]
    departamento_id = empleado["empl_dpto_ID"]

    historico_id = siguiente_id(
        cursor, "HISTORICO", "emphist_ID"
    )

    cursor.execute(
        """
        INSERT INTO HISTORICO (
            emphist_ID,
            emphist_fecha_retiro,
            emphist_cargo_ID,
            emphist_dpto_ID,
            emphist_empl_ID
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            historico_id,
            date.today(),
            cargo_id,
            departamento_id,
            empleado_id
        )
    )

    cursor.execute(
        """
        UPDATE EMPLEADOS
        SET empl_eliminado = 1
        WHERE empl_ID = %s
        """,
        (empleado_id,)
    )

    return historico_id


# Procesar las solicitudes recibidas
def procesar_peticion(peticion):
    conexion = conectar()

    if conexion is None:
        return {
            "estado": "error",
            "mensaje": "No fue posible conectar con MySQL."
        }

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        accion = peticion.get("accion")
        datos = peticion.get("datos", {})

        if accion == "registrar_pais":
            resultado = registrar_pais(cursor, datos)
            conexion.commit()
            mensaje = "País registrado correctamente."

        elif accion == "registrar_ciudad":
            resultado = registrar_ciudad(cursor, datos)
            conexion.commit()
            mensaje = "Ciudad registrada correctamente."

        elif accion == "registrar_localizacion":
            resultado = registrar_localizacion(cursor, datos)
            conexion.commit()
            mensaje = "Localización registrada correctamente."

        elif accion == "registrar_departamento":
            resultado = registrar_departamento(cursor, datos)
            conexion.commit()
            mensaje = "Departamento registrado correctamente."

        elif accion == "registrar_cargo":
            resultado = registrar_cargo(cursor, datos)
            conexion.commit()
            mensaje = "Cargo registrado correctamente."

        elif accion == "registrar_empleado":
            resultado = registrar_empleado(cursor, datos)
            conexion.commit()
            mensaje = "Empleado registrado correctamente."

        elif accion == "consultar_empleado":
            resultado = consultar_empleado(cursor, datos)
            mensaje = (
                "Consulta realizada correctamente."
                if resultado else "Empleado no encontrado."
            )

        elif accion == "actualizar_direccion":
            resultado = actualizar_direccion(cursor, datos)
            conexion.commit()
            mensaje = "Dirección y ciudad actualizadas correctamente."

        elif accion == "retirar_empleado":
            resultado = retirar_empleado(cursor, datos)
            conexion.commit()
            mensaje = "Empleado retirado y registrado en HISTORICO."

        else:
            raise ValueError("Acción no reconocida.")

        return {
            "estado": "correcto",
            "mensaje": mensaje,
            "resultado": resultado
        }

    except Exception as error:
        conexion.rollback()

        return {
            "estado": "error",
            "mensaje": str(error)
        }

    finally:
        if cursor is not None:
            cursor.close()

        conexion.close()


# Iniciar servidor TCP
def iniciar_servidor():
    servidor = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    servidor.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    servidor.bind((HOST, PUERTO))
    servidor.listen()

    print("===================================")
    print(" SERVIDOR DE RECURSOS HUMANOS")
    print("===================================")
    print(f"Servidor escuchando en {HOST}:{PUERTO}")

    while True:
        conexion_cliente, direccion = servidor.accept()

        with conexion_cliente:
            print(f"\nCliente conectado: {direccion}")

            archivo = conexion_cliente.makefile(
                "r", encoding="utf-8"
            )

            linea = archivo.readline()

            if not linea:
                archivo.close()
                continue

            try:
                peticion = json.loads(linea)
                respuesta = procesar_peticion(peticion)

            except json.JSONDecodeError:
                respuesta = {
                    "estado": "error",
                    "mensaje": "Solicitud JSON no válida."
                }

            respuesta_json = json.dumps(
                respuesta,
                default=str,
                ensure_ascii=False
            )

            conexion_cliente.sendall(
                (respuesta_json + "\n").encode("utf-8")
            )

            archivo.close()

            print("Solicitud procesada.")
            print("Respuesta enviada al cliente.")


if __name__ == "__main__":
    iniciar_servidor()
