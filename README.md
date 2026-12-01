# Sistema de Recursos Humanos

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de un sistema de gestión de Recursos Humanos que permite administrar la información de países, ciudades, localizaciones, departamentos, cargos y empleados.

El sistema utiliza una arquitectura cliente-servidor mediante sockets TCP. El cliente envía solicitudes al servidor, el cual procesa las operaciones y realiza las consultas y modificaciones correspondientes en la base de datos MySQL.

## 2. Objetivo general

Desarrollar un sistema de gestión de Recursos Humanos mediante comunicación cliente-servidor utilizando sockets TCP y una base de datos relacional en MySQL, permitiendo realizar operaciones de registro, consulta, actualización y retiro de empleados.
Objetivos específicos

## 2.1 Objetivos especificos
1. Diseñar e implementar una base de datos relacional en MySQL para almacenar y administrar la información de países, ciudades, localizaciones, departamentos, cargos y empleados, estableciendo relaciones mediante claves primarias y foráneas que garanticen la integridad de los datos.

2. Desarrollar una arquitectura cliente-servidor mediante sockets TCP en Python que permita enviar y recibir solicitudes utilizando mensajes en formato JSON para ejecutar operaciones de registro, consulta, actualización y retiro de empleados.

3. Implementar y verificar operaciones transaccionales sobre la base de datos que permitan actualizar la información de los empleados, registrar sus retiros en la tabla HISTORICO y garantizar la consistencia de la información mediante mecanismos de confirmación y reversión de transacciones.

## 3. Tecnologías utilizadas

- Python 3.
- MySQL Community Server.
- MySQL Workbench.
- Sockets TCP.
- JSON.
- Visual Studio Code.
- Biblioteca mysql-connector-python.

## 4. Estructura del proyecto

```text
Entrega3_RecursosHumanos/
│
├── cliente.py
├── servidor.py
├── conexion.py
├── README.md
└── recursos_humanos_actualizado.mwb
```

El archivo del modelo de Workbench debe incluirse en esta carpeta para compartir el diagrama actualizado.

## 5. Funcionalidades

El sistema permite realizar las siguientes operaciones:

1. Registrar países.
2. Registrar ciudades.
3. Registrar localizaciones.
4. Registrar departamentos.
5. Registrar cargos.
6. Registrar empleados.
7. Consultar información de empleados.
8. Actualizar la dirección y ciudad de un empleado.
9. Retirar empleados mediante eliminación lógica y registrar el movimiento en la tabla HISTORICO.

## 6. Base de datos

El proyecto utiliza una base de datos llamada `recursos_humanos`, compuesta por las siguientes tablas:

- PAISES
- CIUDADES
- LOCALIZACIONES
- DEPARTAMENTOS
- CARGOS
- EMPLEADOS
- HISTORICO

Se implementaron relaciones mediante claves foráneas para mantener la integridad de la información.

También se incorporaron relaciones entre departamentos y localizaciones, empleados e histórico, y empleados y sus localizaciones individuales.

## 7. Instalación y configuración

### Requisitos previos

- Tener instalado Python.
- Tener instalado MySQL Server.
- Tener disponible la base de datos `recursos_humanos`.
- Tener instalado Visual Studio Code.

### Instalar el conector de MySQL

Ejecutar en la terminal:

```bash
pip install mysql-connector-python
```

### Configurar la conexión

En el archivo `conexion.py` se configuran los parámetros de conexión a MySQL:

- Host.
- Usuario.
- Contraseña.
- Nombre de la base de datos.

La contraseña debe configurarse localmente y no publicarse en el repositorio.

## 8. Ejecución del sistema

El sistema necesita dos terminales.

### Iniciar el servidor

En la primera terminal ejecutar:

```bash
python servidor.py
```

El servidor queda escuchando solicitudes en la dirección local `127.0.0.1` y el puerto `5000`.

### Iniciar el cliente

En una segunda terminal ejecutar:

```bash
python cliente.py
```

El cliente presenta un menú desde el cual se pueden seleccionar las operaciones disponibles.

## 9. Comunicación cliente-servidor

La comunicación se realiza mediante sockets TCP.

El cliente envía las solicitudes al servidor utilizando mensajes en formato JSON. El servidor interpreta la operación solicitada, interactúa con la base de datos MySQL y devuelve una respuesta al cliente.

Las operaciones que modifican información utilizan transacciones para confirmar los cambios o realizar una reversión cuando ocurre un error.

## 10. Pruebas realizadas

Durante el desarrollo se realizaron pruebas de:

Conexión con la base de datos.

Comunicación entre cliente y servidor.

Registro de países, ciudades, localizaciones, departamentos y cargos.

Registro y consulta de empleados.

Actualización individual de dirección y ciudad.

Retiro lógico de empleados.

Registro de movimientos en HISTORICO.

Verificación de los cambios directamente en MySQL Workbench.

## 11. Conclusión


El desarrollo permitió implementar un sistema cliente-servidor conectado a una base de datos relacional, aplicando conceptos de programación con sockets TCP, consultas SQL, integridad referencial y manejo de transacciones.

El sistema facilita la administración de la información de Recursos Humanos y permite verificar los resultados de las operaciones realizadas desde el cliente.
