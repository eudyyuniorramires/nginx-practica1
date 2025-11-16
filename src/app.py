from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def hello():
    try:
        conn = mysql.connector.connect(
            host="db",
            user="root",
            password="rootpassword",
            database="testdb"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT 'Conexion exitosa a MySQL!'")
        result = cursor.fetchone()[0]
        return f"Hola mundo! - {result}"
    except Exception as e:
        return f"Hola mundo! No se pudo conectar a MySQL: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
