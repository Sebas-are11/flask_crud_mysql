from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Configuración de la base de datos
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="desarrollo_web"
)

cursor = db.cursor(dictionary=True)

@app.route('/')
def index():
    return redirect(url_for('productos'))

@app.route('/productos')
def productos():
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    return render_template("productos.html", productos=productos)

@app.route('/crear', methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form["nombre"]
        precio = request.form["precio"]
        stock = request.form["stock"]
        cursor.execute("INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)", (nombre, precio, stock))
        db.commit()
        return redirect(url_for("productos"))
    return render_template("crear.html")

@app.route('/editar/<int:id>', methods=["GET", "POST"])
def editar(id):
    if request.method == "POST":
        nombre = request.form["nombre"]
        precio = request.form["precio"]
        stock = request.form["stock"]
        cursor.execute("UPDATE productos SET nombre=%s, precio=%s, stock=%s WHERE id_producto=%s", (nombre, precio, stock, id))
        db.commit()
        return redirect(url_for("productos"))
    cursor.execute("SELECT * FROM productos WHERE id_producto=%s", (id,))
    producto = cursor.fetchone()
    return render_template("editar.html", producto=producto)

@app.route('/eliminar/<int:id>', methods=["GET", "POST"])
def eliminar(id):
    if request.method == "POST":
        cursor.execute("DELETE FROM productos WHERE id_producto=%s", (id,))
        db.commit()
        return redirect(url_for("productos"))
    cursor.execute("SELECT * FROM productos WHERE id_producto=%s", (id,))
    producto = cursor.fetchone()
    return render_template("eliminar.html", producto=producto)

if __name__ == '__main__':
    app.run(debug=True)
