# Importamos la librería para interactuar con el sistema operativo (rutas de archivos, variables de entorno)
import os

# Importamos el conector oficial de MySQL para Python
import mysql.connector

# Importamos FastMCP para crear el servidor de herramientas compatible con clientes como Claude Desktop
from fastmcp import FastMCP

# Importamos la función para cargar variables desde un archivo de texto oculto (.env)
from dotenv import load_dotenv

# Importamos la librería oficial de Google GenAI para interactuar con Gemini
from google import genai

# Buscamos el archivo '.env' en la misma carpeta donde está corriendo este script y cargamos sus variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

# Creamos la instancia del servidor MCP y le ponemos el nombre "Servidor Demo"
mcp = FastMCP("Servidor Demo")

# Creamos el cliente para conectarnos con la API de Google usando la API Key que cargamos del archivo .env
cliente_ia = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Definimos la función que se encarga de abrir la conexión a la base de datos MySQL
def get_connection():
    # Retornamos la conexión configurada con las credenciales que lee del .env (y valores por defecto si no existen)
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),        # Dirección del servidor de BD (por defecto localhost)
        user=os.getenv("DB_USER", "root"),             # Usuario de la BD (por defecto root)
        password=os.getenv("DB_PASSWORD", ""),         # Contraseña de la BD (por defecto vacía)
        database=os.getenv("DB_NAME", "ejconexion")    # Nombre de la base de datos a usar
    )


# Registramos la función 'suma' como una herramienta del servidor MCP
@mcp.tool
def suma(a: int, b: int) -> int:
    """Suma dos números"""
    # Retorna el resultado de sumar el parámetro 'a' con el parámetro 'b'
    return a + b


# Registramos la función 'saludar' como una herramienta del servidor MCP
@mcp.tool
def saludar(nombre: str) -> str:
    # Retorna una cadena de texto saludando al nombre que se le pase como argumento
    return f"Hola {nombre}"


# Registramos la herramienta para verificar que la base de datos responda correctamente
@mcp.tool
def conectar_mysql() -> str:
    """Verifica la conexión a la base de datos usando las credenciales del .env"""
    try:
        # Intentamos obtener la conexión llamando a nuestra función 'get_connection'
        connection = get_connection()
        # Si tiene éxito, cerramos la conexión de inmediato para no dejarla abierta
        connection.close()
        # Retornamos un mensaje confirmando que todo está en orden
        return "Conexión exitosa a la base de datos"
    except mysql.connector.Error as err:
        # Si ocurre un error en la conexión (credenciales mal, server apagado, etc.), capturamos el error y lo devolvemos
        return f"Error: {err}"


# Registramos la herramienta para extraer la lista de usuarios
@mcp.tool
def consultar_usuarios():
    """Consulta todos los usuarios de la base de datos"""
    try:
        # Abrimos la conexión con la base de datos
        connection = get_connection()
        # Creamos un cursor configurado para que devuelva los registros como diccionarios (clave: valor) en vez de tuplas planas
        cursor = connection.cursor(dictionary=True)
        # Ejecutamos la consulta SQL para traer columnas específicas de la tabla 'usuarios'
        cursor.execute("SELECT id, nombre, email, telefono, fecha_creacion FROM usuarios")
        # Guardamos todos los registros obtenidos en la variable 'resultados'
        resultados = cursor.fetchall()
        # Cerramos el cursor de la base de datos para liberar memoria
        cursor.close()
        # Cerramos la conexión activa con MySQL
        connection.close()
        # Retornamos la lista de usuarios obtenidos
        return resultados
    except mysql.connector.Error as err:
        # Si falla la consulta o la conexión, capturamos el error de MySQL y lo devolvemos como texto
        return f"Error: {err}"


# Registramos la herramienta para escribir archivos en el almacenamiento local
@mcp.tool
def crear_archivo(nombre_archivo: str, contenido: str) -> str:
    """Crea un archivo de texto con el contenido especificado."""
    try:
        # Abrimos el archivo en modo escritura ('w') usando codificación UTF-8 para evitar problemas con acentos o eñes
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            # Escribimos el contenido recibido dentro del archivo
            archivo.write(contenido)
        # Si se escribe con éxito, retornamos un mensaje de confirmación
        return f"Archivo '{nombre_archivo}' creado exitosamente."
    except Exception as e:
        # Si falla (por falta de permisos de escritura, ruta inválida, etc.), capturamos la excepción y la retornamos
        return f"Error: {str(e)}"


# Registramos la herramienta para procesar consultas de inteligencia artificial con Gemini
@mcp.tool
def preguntar_ia(mensaje: str) -> str:
    """Envía un mensaje de texto a Gemini y regresa la respuesta"""
    try:
        # Llamamos al cliente de IA para generar contenido
        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash",  # Indicamos el modelo específico a utilizar
            contents=mensaje           # Le enviamos el prompt o mensaje del usuario
        )
        # Extraemos y retornamos únicamente el texto plano de la respuesta de la IA
        return respuesta.text

    except Exception as e:
        # Si la API Key está mal, no hay internet, o el modelo falla, capturamos el error y lo reportamos
        return f"Error al consultar la IA: {str(e)}"


# Verificamos si este script se está ejecutando de forma directa (y no importado como módulo)
if __name__ == "__main__":
    # Arrancamos el servidor MCP para que quede escuchando las peticiones del cliente
    mcp.run()