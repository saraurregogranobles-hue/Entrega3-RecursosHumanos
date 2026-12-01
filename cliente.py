import socket
import json

HOST = "127.0.0.1"
PUERTO = 5000


def enviar_peticion(accion, datos=None):
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PUERTO))

        peticion = {
            "accion": accion,
            "datos": datos or {}
        }

        mensaje = json.dumps(peticion, ensure_ascii=False) + "\n"
        cliente.sendall(mensaje.encode("utf-8"))

        archivo = cliente.makefile("r", encoding="utf-8")
        respuesta = json.loads(archivo.readline())
        archivo.close()

        print("\n========== RESPUESTA DEL SERVIDOR ==========")
        print(respuesta["mensaje"])

        if respuesta.get("resultado") is not None:
            print("Resultado:", respuesta["resultado"])

        return respuesta

    except ConnectionRefusedError:
        print("No se pudo conectar con el servidor.")
        print("Verifica que servidor.py esté ejecutándose.")

    except Exception as error:
        print("Error:", error)

    finally:
        cliente.close()
        print("RESPUESTA COMPLETA:", respuesta)


def registrar_pais():
    print("\n======================================")
    print("          REGISTRAR PAÍS")
    print("======================================")

    nombre = input("Nombre del país: ").strip()

    if not nombre:
        print("Error: debes ingresar el nombre del país.")
        return

    respuesta = enviar_peticion("registrar_pais", {
        "nombre": nombre
    })

    if respuesta and respuesta.get("estado") == "correcto":
        print("\n======================================")
        print("¡PAÍS REGISTRADO CORRECTAMENTE!")
        print("Nombre:", nombre)
        print("ID:", respuesta.get("resultado"))
        print("======================================")
    elif respuesta:
        print("\nNo se pudo registrar el país.")
        print("Motivo:", respuesta.get("mensaje"))


def registrar_ciudad():
    nombre = input("Nombre de la ciudad: ")
    pais_id = int(input("ID del país: "))

    enviar_peticion("registrar_ciudad", {
        "nombre": nombre,
        "pais_ID": pais_id
    })


def registrar_localizacion():
    direccion = input("Dirección: ")
    ciudad_id = int(input("ID de la ciudad: "))

    enviar_peticion("registrar_localizacion", {
        "direccion": direccion,
        "ciudad_ID": ciudad_id
    })


def registrar_departamento():
    nombre = input("Nombre del departamento: ")
    localizacion_id = int(input("ID de la localización: "))

    enviar_peticion("registrar_departamento", {
        "nombre": nombre,
        "localizacion_ID": localizacion_id
    })


def registrar_cargo():
    nombre = input("Nombre del cargo: ")
    sueldo_minimo = float(input("Sueldo mínimo: "))
    sueldo_maximo = float(input("Sueldo máximo: "))

    enviar_peticion("registrar_cargo", {
        "nombre": nombre,
        "sueldo_minimo": sueldo_minimo,
        "sueldo_maximo": sueldo_maximo
    })


def registrar_empleado():
    print("\n--- REGISTRO DE EMPLEADO ---")

    datos = {
        "primer_nombre": input("Primer nombre: "),
        "segundo_nombre": input("Segundo nombre: ") or None,
        "email": input("Correo: ") or None,
        "fecha_nacimiento": input("Fecha de nacimiento (AAAA-MM-DD): ") or None,
        "sueldo": float(input("Sueldo: ")),
        "comision": float(input("Comisión (si no tiene, escribe 0): ")),
        "cargo_ID": int(input("ID del cargo: ")),
        "gerente_ID": int(input("ID del gerente (0 si no tiene): ")) or None,
        "departamento_ID": int(input("ID del departamento: ")),
        "localizacion_ID": int(input("ID de la localización: "))
    }

    enviar_peticion("registrar_empleado", datos)



def consultar_empleado():
    print("\n======================================")
    print("          CONSULTAR EMPLEADO")
    print("======================================")

    try:
        empleado_id = int(input("Ingrese el ID del empleado: "))

        respuesta = enviar_peticion("consultar_empleado", {
            "empleado_ID": empleado_id
        })

        if respuesta and respuesta.get("estado") == "correcto":

            empleado = respuesta.get("resultado")

            if empleado:
                print("\n")
                print("======================================")
                print("         FICHA DEL EMPLEADO")
                print("======================================")

                print(f"ID del empleado:       {empleado.get('empl_ID')}")
                print(f"Primer nombre:         {empleado.get('empl_primer_nombre')}")
                print(f"Segundo nombre:        {empleado.get('empl_segundo_nombre') or 'No registrado'}")
                print(f"Correo electrónico:    {empleado.get('empl_email') or 'No registrado'}")
                print(f"Fecha de nacimiento:   {empleado.get('empl_fecha_nac') or 'No registrada'}")

                print("--------------------------------------")
                print("INFORMACIÓN LABORAL")
                print("--------------------------------------")

                print(f"Sueldo:                ${empleado.get('empl_sueldo') or 'No registrado'}")
                print(f"Comisión:              ${empleado.get('empl_comision') or 'No registrada'}")
                print(f"ID del cargo:          {empleado.get('empl_cargo_ID')}")
                print(f"ID del gerente:        {empleado.get('empl_Gerente_ID') or 'No asignado'}")
                print(f"ID del departamento:   {empleado.get('empl_dpto_ID')}")

                print("--------------------------------------")
                print("INFORMACIÓN DE UBICACIÓN")
                print("--------------------------------------")

                print(f"ID de localización:    {empleado.get('empl_localiz_ID')}")
                print(f"Dirección:             {empleado.get('localiz_direccion') or 'No registrada'}")
                print(f"Ciudad:                {empleado.get('ciud_nombre') or 'No registrada'}")

                print("--------------------------------------")
                estado = "Retirado" if empleado.get("empl_eliminado") == 1 else "Activo"
                print(f"Estado del empleado:   {estado}")

                print("======================================")
                print("       FIN DE LA CONSULTA")
                print("======================================")

            else:
                print("\nNo se encontró ningún empleado con ese ID.")

        elif respuesta:
            print("\nError en la consulta:", respuesta.get("mensaje"))

        else:
            print("\nNo se recibió respuesta del servidor.")

    except ValueError:
        print("\nError: ingrese un ID numérico válido.")

    input("\nPresiona ENTER para regresar al menú...")

def actualizar_direccion():
    empleado_id = int(input("ID del empleado: "))
    direccion = input("Nueva dirección: ")
    ciudad_id = int(input("ID de la nueva ciudad: "))

    enviar_peticion("actualizar_direccion", {
        "empleado_ID": empleado_id,
        "direccion": direccion,
        "ciudad_ID": ciudad_id
    })


def retirar_empleado():
    empleado_id = int(input("ID del empleado que deseas retirar: "))

    confirmar = input(
        "¿Confirmas el retiro del empleado? (S/N): "
    ).upper()

    if confirmar == "S":
        enviar_peticion("retirar_empleado", {
            "empleado_ID": empleado_id
        })
    else:
        print("Operación cancelada.")


def mostrar_menu():
    while True:
        print("\n======================================")
        print(" SISTEMA DE RECURSOS HUMANOS")
        print("======================================")
        print("1. Registrar país")
        print("2. Registrar ciudad")
        print("3. Registrar localización")
        print("4. Registrar departamento")
        print("5. Registrar cargo")
        print("6. Registrar empleado")
        print("7. Consultar empleado")
        print("8. Actualizar dirección y ciudad")
        print("9. Retirar empleado")
        print("0. Salir")
        print("======================================")

        opcion = input("Selecciona una opción: ").strip()

        operaciones = {
            "1": registrar_pais,
            "2": registrar_ciudad,
            "3": registrar_localizacion,
            "4": registrar_departamento,
            "5": registrar_cargo,
            "6": registrar_empleado,
            "7": consultar_empleado,
            "8": actualizar_direccion,
            "9": retirar_empleado
        }

        if opcion == "0":
            print("Gracias por utilizar el sistema.")
            break

        operacion = operaciones.get(opcion)

        if operacion:
            try:
                print("\nIniciando operación...")
                operacion()
                print("\nOperación finalizada.")
            except Exception as error:
                print("\nERROR AL EJECUTAR LA OPERACIÓN:")
                print(error)
        else:
            print("Opción no válida.")

        input("\nPresiona ENTER para volver al menú...")
        

if __name__ == "__main__":
    mostrar_menu()
