# Instrucciones para un servidor MCP

## Python --version
Muestra la version actual de python

## python -m venv mi_mcp_server
Crea un entorno virtual

## Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
Desbloquea la ejecucion de script de terceros

## .\mi_mcp_server\Scripts\Activate.ps1
Comando para activar el entorno virtual

## deactivate
Concluye y cierra el entorno virtual

## python -m pip install --upgrade pip
Actualiza PIP

## pip install fastmcp
instalar FastMCP: FastMCP es un paquete de Python de alto nivel diseñado para crear servidores MCP (Model Context Protocol)
El protocolo MCP (creado por Anthropic) permite que los modelos de Inteligencia Artificial (como Claude, Gemini, ChatGPT o asistentes locales) se conecten de forma segura a tus herramientas, datos, bases de datos o servicios externos


## pip install uv
UV es la alternativa controlada del entorno virtual tradicional
uv es un gestor de proyectos y paquetes de python extremadamente rapido creadopor la empresa Astral
(los mismos creadores de Ruff, el linter de python mas popular de la actualidad). Esto escrito en Rust.


## pip install python-dotenv
dotenv (o python-dotenv en el ecosistema de Python) es una librería que sirve para cargar variables de entorno desde un archivo .env local directamente a tu aplicación.
Su objetivo principal es permitirte gestionar la configuración y las credenciales secretas de tus proyectos de forma segura y separada del código fuente.

## pip install openai
Paquete utilizado para conectarnos a ChatGPT

## pip install anthropic
Instalar antropic
El paquete anthropic es la librería cliente oficial de Python desarrollada por la empresa Anthropic. 
Sirve para conectar tus aplicaciones de Python con la familia de modelos de IA Claude (como Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Haiku, etc.).

## python server.py
## fastmcp run server.py
Ejecuta y deja corriendo el servicio de MCP. Es justo cuando ejecutamos el archivo server.py

## npm install -g @modelcontextprotocol/inspector
instala la pagina web denominada MCP inspector, previa instalacion de Node JS

## ncp-inspector
Comando para ejecutar el inspector MCP. Es la pagina web

## podemos instalar algunas dependencias:
pip install requests
pip install pandas
pip install numpy
pip install matplotlib
pip install sqlalchemy
pip install pydantic
pip install rich

## pip freeze > requirements.txt
Crea una lista dde requerimientos, algo similar a tener una lista de dependencias.

## pip install -r requirements.txt
Instala y ejecuta cada requerimiento registrado en la lista de requerimientos

## npx @modelcontextprotocol/inspector fastmcp run server.py
Este comando reemplaza dos comandos anteriores: fastmcp run y mcp-inspector
                                                            