import sqlite3
import bcrypt


class Autenticacion:
    def __init__(self, db_name="usuarios.db"):
        self.db_name = db_name
        self._crear_tabla()

    def _obtener_conexion(self):
        return sqlite3.connect(self.db_name)

    def _crear_tabla(self):
        with self._obtener_conexion() as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash BLOB NOT NULL
                )
            """)

            conn.commit()

    def registrar_usuario(self, username, password):
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        try:
            with self._obtener_conexion() as conn:
                cursor = conn.cursor()

                cursor.execute(
                    "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                    (username, password_hash)
                )

                conn.commit()

            return True

        except sqlite3.IntegrityError:
            print("El usuario ya existe.")
            return False

    def autenticar(self, username, password):
        with self._obtener_conexion() as conn:
            cursor = conn.cursor()

            cursor.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (username,)
            )

            resultado = cursor.fetchone()

            if not resultado:
                return False

            password_hash = resultado[0]

            return bcrypt.checkpw(
                password.encode("utf-8"),
                password_hash
            )


# Ejemplo de uso
if __name__ == "__main__":
    auth = AuthSQLite()

    # Registrar usuario
    auth.registrar_usuario("admin", "123456")

    # Login
    if auth.autenticar("admin", "123456"):
        print("Login correcto")
    else:
        print("Usuario o contraseña incorrectos")