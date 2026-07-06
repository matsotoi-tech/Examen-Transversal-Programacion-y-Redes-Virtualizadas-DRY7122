import hashlib
import sqlite3
from flask import Flask, render_template, request


app = Flask(__name__)
DB_NAME = "usuarios.db"




def inicializar_base_de_datos():
   """Crea la base de datos, la tabla e inserta los integrantes con hash."""
   conexion = sqlite3.connect(DB_NAME)
   cursor = conexion.cursor()


   cursor.execute(
       """
       CREATE TABLE IF NOT EXISTS usuarios (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           nombre TEXT UNIQUE NOT NULL,
           password_hash TEXT NOT NULL
       )
   """
   )




   cursor.execute("SELECT COUNT(*) FROM usuarios")
   if cursor.fetchone()[0] == 0:
       integrantes = ["Cristobal Reyes", "Felipe Railef", "Matias Soto", "Ignacio Martinez"]
       password_comun = "sas1234"


       hash_objeto = hashlib.sha256(password_comun.encode("utf-8"))
       password_encriptada = hash_objeto.hexdigest()


       for integrante in integrantes:
           cursor.execute(
               "INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)",
               (integrante, password_encriptada),
           )


       conexion.commit()
       print("Base de datos inicializada con los integrantes con éxito.")


   conexion.close()




@app.route("/", methods=["GET", "POST"])
def login():
   mensaje = None
   if request.method == "POST":
       usuario_ingresado = request.form["username"]
       password_ingresada = request.form["password"]


       hash_ingresado = hashlib.sha256(
           password_ingresada.encode("utf-8")
       ).hexdigest()


       conexion = sqlite3.connect(DB_NAME)
       cursor = conexion.cursor()
       cursor.execute(
           "SELECT * FROM usuarios WHERE nombre = ? AND password_hash = ?",
           (usuario_ingresado, hash_ingresado),
       )
       resultado = cursor.fetchone()
       conexion.close()


       if resultado:
           mensaje = f"¡Bienvenido(a) {usuario_ingresado}! Autenticación exitosa."
       else:
           mensaje = "Error: Usuario o contraseña incorrectos."


   return render_template("login.html", mensaje=mensaje)




if __name__ == "__main__":
   inicializar_base_de_datos()


   app.run(host="0.0.0.0", port=5800, debug=True)
