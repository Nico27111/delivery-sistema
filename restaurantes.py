# restaurantes.py
import sqlite3

DB_NAME = "delivery_app.db"

class Restaurante:
    def __init__(self, nombre, direccion, telefono, categoria, id=None):
        self.id = id
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.categoria = categoria

    def __str__(self):
        return (
            f"Restaurante(id={self.id}, "
            f"nombre='{self.nombre}', "
            f"direccion='{self.direccion}', "
            f"telefono='{self.telefono}', "
            f"categoria='{self.categoria}')"
        )

def crear_restaurante(nombre, direccion, telefono, categoria):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO restaurantes (nombre, direccion, telefono, categoria) VALUES (?, ?, ?, ?)",
        (nombre, direccion, telefono, categoria),
    )
    conn.commit()
    conn.close()


def obtener_restaurantes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM restaurantes")
    restaurantes = cursor.fetchall()
    conn.close()
    return restaurantes


def eliminar_restaurante(restaurante_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM restaurantes WHERE id = ?", (restaurante_id,))
    conn.commit()
    conn.close()

