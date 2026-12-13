import sqlite3

DB_NAME = "delivery_app.db"


class Repartidor:
    def __init__(self, nombre, telefono, correo, id=None):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def crear(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO repartidores (nombre, telefono, correo)
            VALUES (?, ?, ?)
            """,
            (self.nombre, self.telefono, self.correo)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def obtener_todos():
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM repartidores")

        repartidores = cursor.fetchall()

        conn.close()

        return repartidores

    def actualizar(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE repartidores
            SET nombre = ?, telefono = ?, correo = ?
            WHERE id = ?
            """,
            (self.nombre, self.telefono, self.correo, self.id)
        )

        conn.commit()
        conn.close()

    @staticmethod
    def eliminar(repartidor_id):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM repartidores WHERE id = ?",
            (repartidor_id,)
        )

        conn.commit()
        conn.close()

    def __str__(self):
        return (
            f"Repartidor(id={self.id}, "
            f"nombre='{self.nombre}', "
            f"telefono='{self.telefono}', "
            f"correo='{self.correo}')"
        )
