import sqlite3
import hashlib
from flask import Flask, request

app = Flask(__name__)
DB_NAME = "usuarios.db"

# 1. CÓDIGO SQL: Crear base de datos y registrar integrantes si no existen
conexion = sqlite3.connect(DB_NAME)
cursor = conexion.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (nombre TEXT, password_hash TEXT)")

# Insertar datos solo si la tabla está vacía
cursor.execute("SELECT COUNT(*) FROM usuarios")
if cursor.fetchone()[0] == 0:
    integrantes = [
        ("Augusto Ossandón", "duoc2026"),
        ("Nicolás Posada", "redes2026"),
        ("Samuel Marín", "sdn2026")
    ]
    for nombre, clave in integrantes:
        # 2. CÓDIGO HASH: Cifrar la contraseña con SHA-256
        hash_clave = hashlib.sha256(clave.encode()).hexdigest()
        cursor.execute("INSERT INTO usuarios VALUES (?, ?)", (nombre, hash_clave))
    conexion.commit()
conexion.close()


# 3. SITIO WEB: Formulario básico de entrada (HTML puro de clase)
@app.route('/', methods=['GET'])
def formulario():
    return '''
        <h2>Validacion de Integrantes - DRY7122</h2>
        <form action="/validar" method="POST">
            Usuario (Nombre Completo): <input type="text" name="txt_user"><br><br>
            Contraseña: <input type="password" name="txt_pass"><br><br>
            <input type="submit" value="Validar Credenciales">
        </form>
    '''


# 4. VALIDACIÓN: Ruta que procesa los datos enviados por el usuario
@app.route('/validar', methods=['POST'])
def validar():
    usuario_ingresado = request.form['txt_user']
    password_ingresado = request.form['txt_pass']
    
    # Calcular el hash de lo que escribió el usuario para poder compararlo
    hash_ingresado = hashlib.sha256(password_ingresado.encode()).hexdigest()
    
    # Consultar en la base de datos SQL
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM usuarios WHERE nombre=? AND password_hash=?", (usuario_ingresado, hash_ingresado))
    resultado = cur.fetchone()
    conn.close()
    
    if resultado:
        return f"<h3>Acceso Permitido. Bienvenido {usuario_ingresado}</h3>"
    else:
        return "<h3>Acceso Denegado. Credenciales incorrectas.</h3>"


if __name__ == '__main__':
    # 5. PUERTO 5800: Requerimiento obligatorio de la pauta
    app.run(host='0.0.0.0', port=5800)