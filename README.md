# Proyecto Flask MVC

Aplicación desarrollada con **Python 3.12** y **Flask**, organizada mediante el patrón **Modelo–Vista–Controlador (MVC)**.

El proyecto utiliza:

- MySQL como base de datos relacional.
- MongoDB como base de datos NoSQL.
- Jinja2 para las plantillas HTML.
- `jsonify()` para generar respuestas JSON.
- `python-dotenv` para administrar variables de entorno.

## Requisitos

Antes de iniciar, debe estar instalado:

- Python 3.12
- MySQL
- MongoDB
- Visual Studio Code u otro editor
- Git, si se utilizará control de versiones

Verificar Python:

```powershell
py -3.12 --version
```

## Crear el entorno virtual

Abrir PowerShell en la carpeta raíz del proyecto:

```powershell
py -3.12 -m venv venv
```

## Activar el entorno virtual

```powershell
.\venv\Scripts\activate
```

Si PowerShell bloquea la activación:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Cuando esté activo, aparecerá `(venv)` al comienzo de la terminal.

## Actualizar pip

```powershell
python -m pip install --upgrade pip
```

## Instalar las dependencias

```powershell
pip install Flask mysql-connector-python pymongo python-dotenv
```

Flask incluye automáticamente **Jinja2** y `jsonify()`, por lo que no deben instalarse por separado.

## Verificar las dependencias

```powershell
pip show Flask Jinja2 mysql-connector-python pymongo python-dotenv
```

## Guardar las dependencias

```powershell
pip freeze > requirements.txt
```

Para instalar posteriormente las dependencias guardadas:

```powershell
pip install -r requirements.txt
```

## Variables de entorno

Crear un archivo llamado `.env` en la raíz del proyecto:

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=contraseña
MYSQL_DATABASE=nombre_base_datos

MONGO_URI=mongodb://localhost:27017/
MONGO_DATABASE=nombre_base_datos
```

No publicar contraseñas reales en GitHub.

Agregar `.env` al archivo `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

## Importaciones principales

```python
from flask import Flask, jsonify, render_template
import mysql.connector
from pymongo import MongoClient
from dotenv import load_dotenv
```

## Estructura general del proyecto

```text
proyecto_flask/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
├── .gitignore
│
├── config/
│   └── database.py
│
├── models/
│   ├── modelo_mysql.py
│   └── modelo_mongo.py
│
├── controllers/
│   └── controlador.py
│
├── views/
│   └── rutas.py
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    ├── js/
    └── images/
```

## Ejecutar el proyecto

Con el entorno virtual activo:

```powershell
python app.py
```

También puede utilizarse:

```powershell
flask --app app run --debug
```

Si el proyecto utiliza una función `create_app()`:

```powershell
flask --app app:create_app run --debug
```

## Abrir la aplicación

En el navegador:

```text
http://127.0.0.1:5000
```

## Uso de plantillas HTML

Las plantillas Jinja2 deben guardarse dentro de `templates/`.

Ejemplo:

```python
return render_template("index.html", productos=productos)
```

En la plantilla HTML:

```html
{% for producto in productos %}
    <p>{{ producto.nombre }}</p>
{% endfor %}
```

## Respuestas JSON

Para mostrar listas, diccionarios o variables en formato JSON:

```python
return jsonify({
    "mensaje": "Consulta realizada correctamente",
    "datos": productos
})
```

También se pueden retornar varios valores:

```python
return jsonify({
    "nombre": nombre,
    "precio": precio,
    "disponible": disponible
})
```

## Mostrar información durante las pruebas

Mostrar contenido en el navegador:

```python
return jsonify(variable=variable)
```

Mostrar contenido en la terminal:

```python
print(variable)
```

## Desactivar el entorno virtual

```powershell
deactivate
```


```
===================================
SOLO COMANDOS
===================================
```

# Verificar Python 3.12
py -3.12 --version

# Crear el entorno virtual
py -3.12 -m venv venv

# Activar el entorno virtual
.\venv\Scripts\activate

# Si PowerShell bloquea la activación
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1

# Actualizar pip
python -m pip install --upgrade pip

# Instalar Flask, el conector de MySQL, el de MongoDB y dotenv
pip install Flask mysql-connector-python pymongo python-dotenv

# Verificar las instalaciones
pip show Flask Jinja2 mysql-connector-python pymongo python-dotenv

# Guardar las dependencias
pip freeze > requirements.txt

# Instalar dependencias desde requirements.txt
pip install -r requirements.txt

# Ejecutar directamente
python app.py

# Ejecutar con Flask en modo depuración
flask --app app run --debug

# Ejecutar si el proyecto utiliza create_app()
flask --app app:create_app run --debug

# Desactivar el entorno virtual
deactivate