import psycopg
from models.models import Producto

class ProductosManager:

    def obtener_productos(self, cursor: psycopg.Cursor) -> list:
        cursor.execute("SELECT id, nombre, precio, cantidad FROM producto")
        res = cursor.fetchall()
        return [
            {"id": row[0], "nombre": row[1], "precio": row[2], "cantidad": row[3]}
            for row in res
        ]

    def crear_producto(self, producto: Producto, cursor: psycopg.Cursor):
        cursor.execute(
            "INSERT INTO producto (nombre, precio, cantidad) VALUES (%s, %s, %s)",
            (producto.nombre, producto.precio, producto.cantidad)
        )
        return {"mensaje": "Producto creado"}

    def modificar_producto(self, id: int, producto: Producto, cursor: psycopg.Cursor):
        cursor.execute(
            "UPDATE producto SET nombre=%s, precio=%s, cantidad=%s WHERE id=%s",
            (producto.nombre, producto.precio, producto.cantidad, id)
        )
        return {"mensaje": "Producto modificado"}

    def eliminar_producto(self, id: int, cursor: psycopg.Cursor):
        cursor.execute("DELETE FROM producto WHERE id=%s", (id,))
        return {"mensaje": "Producto eliminado"}
