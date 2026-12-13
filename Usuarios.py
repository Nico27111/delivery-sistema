#Usuarios.py
import sqlite3

DB_NAME = "delivery_app.db"
class Usuario:
    def __init__(
        self,
        username,
        password,
        rol,
        restaurante_id=None,
        cliente_id=None,
        repartidor_id=None,
        id=None
    ):
        self.id = id
        self.username = username
        self.password = password
        self.rol = rol
        self.restaurante_id = restaurante_id
        self.cliente_id = cliente_id
        self.repartidor_id = repartidor_id

    def __str__(self):
        return (
            f"Usuario(id={self.id}, "
            f"username='{self.username}', "
            f"rol='{self.rol}', "
            f"restaurante_id={self.restaurante_id}, "
            f"cliente_id={self.cliente_id}, "
            f"repartidor_id={self.repartidor_id})"
        )
        
#Metodo para Registrar Usuarios Vendor 
def registrar_usuario_vendedor(username, password, restaurante_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO usuarios (username, password, rol, restaurante_id) 
        VALUES (?, ?, 'Vendedor', ?)
    """,
        (username, password, restaurante_id),
    )
    conn.commit()
    conn.close()

#Metodo para obtener Usuarios Vendedores
def obtener_Usuarios_vendedores():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT u.id, u.username, r.nombre 
        FROM usuarios u
        JOIN restaurantes r ON u.restaurante_id = r.id
        WHERE u.rol = 'Vendedor'
    """
    )
    vendedores = cursor.fetchall()
    conn.close()
    return vendedores

#Metodo para eliminar un usuario Vendedor en Especifico
def eliminar_Usuario_vendedor(vendedor_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM usuarios WHERE id = ? AND rol = 'Vendedor'",
        (vendedor_id,),
    )
    conn.commit()
    conn.close()

#Metodo para Registrar Usuario Cliente
def registrar_usuario_cliente(username, password, cliente_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO usuarios (username, password, rol, cliente_id) 
        VALUES (?, ?, 'Cliente', ?)
    """,
        (username, password, cliente_id),
    )
    conn.commit()
    conn.close()

#Metodo para obtener Usuarios Clientes
def obtener_Usuarios_Clientes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT u.id, u.username, r.nombre 
        FROM usuarios u
        JOIN clientes r ON u.cliente_id = r.id
        WHERE u.rol = 'Cliente'
    """
    )
    clientes = cursor.fetchall()
    conn.close()
    return clientes

#Metodo para eliminar un usuario Cliente en Especifico
def eliminar_Usuario_Cliente(cliente_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM usuarios WHERE id = ? AND rol = 'Cliente'",
        (cliente_id,),
    )
    conn.commit()
    conn.close()
    #Metodo para Registrar Usuario Repartidor
def registrar_usuario_Repartidor(username, password, Repartidor_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO usuarios (username, password, rol, Repartidor_id) 
        VALUES (?, ?, 'Repartidor', ?)
    """,
        (username, password, Repartidor_id),
    )
    conn.commit()
    conn.close()

#Metodo para obtener Usuarios Repartidores
def obtener_Usuarios_Repartidores():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT u.id, u.username, r.nombre 
        FROM usuarios u
        JOIN Repartidores r ON u.Repartidor_id = r.id
        WHERE u.rol = 'Repartidor'
    """
    )
    Repartidores = cursor.fetchall()
    conn.close()
    return Repartidores

#Metodo para eliminar un usuario Repartidor en Especifico
def eliminar_Usuario_Repartidor(Repartidor_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM usuarios WHERE id = ? AND rol = 'Repartidor'",
        (Repartidor_id,),
    )
    conn.commit()
    conn.close()

def validar_login(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, username, password, rol,
               restaurante_id, cliente_id, repartidor_id
        FROM usuarios
        WHERE username = ?
        """,
        (username,)
    )

    usuario = cursor.fetchone()

    conn.close()

    if usuario is None:
        return None

    if usuario[2] == password:
        return Usuario(
            id=usuario[0],
            username=usuario[1],
            password=usuario[2],
            rol=usuario[3],
            restaurante_id=usuario[4],
            cliente_id=usuario[5],
            repartidor_id=usuario[6]
        )

    return None    
