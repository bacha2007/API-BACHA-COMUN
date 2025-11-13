import psycopg
from models.models import Pedido

class PedidosManager:

    def obtener_pedidos(self, cursor: psycopg.Cursor) -> list:
        cursor.execute(
            """
            SELECT Pedido.id, Producto.nombre, Producto.precio, Cliente.nombre, Pedido.cantidad
            FROM Pedido
            INNER JOIN Cliente ON Pedido.cliente_id = Cliente.id
            INNER JOIN Producto ON Pedido.producto_id = Producto.id
            """
        )
        res = cursor.fetchall()
        return [
            {"id": row[0], "Producto": row[1], "Precio": row[2], "Cliente": row[3], "Cantidad": row[4]}
            for row in res
        ]

    def obtener_pedido(self, id: int, cursor: psycopg.Cursor) -> list:
        cursor.execute(
            """
            SELECT Pedido.id, Producto.nombre, Producto.precio, Cliente.nombre, Pedido.cantidad
            FROM Pedido
            INNER JOIN Cliente ON Pedido.cliente_id = Cliente.id
            INNER JOIN Producto ON Pedido.producto_id = Producto.id
            WHERE Pedido.id = %s
            """,
            (id,)
        )
        res = cursor.fetchone()
        if res:
            return {"id": res[0], "Producto": res[1], "Precio": res[2], "Cliente": res[3], "Cantidad": res[4]}
        return {"error": f"No se encontró pedido con id {id}"}

    def obtener_pedidos_por_cliente(self, nombre: str, cursor: psycopg.Cursor) -> list:
        cursor.execute("SELECT id FROM cliente WHERE nombre = %s", (nombre,))
        clienteId = cursor.fetchone()
        if not clienteId:
            return {"mensaje": "No se encontró ningún cliente"}
        cursor.execute(
            """
            SELECT Pedido.id, Producto.nombre, Producto.precio, Pedido.cantidad
            FROM Pedido
            INNER JOIN Producto ON Pedido.producto_id = Producto.id
            WHERE Pedido.cliente_id = %s
            """,
            (clienteId[0],)
        )
        res = cursor.fetchall()
        return [
            {"id": row[0], "Producto": row[1], "Precio": row[2], "Cantidad": row[3]}
            for row in res
        ]

    def crear_pedido(self, pedido: Pedido, cursor: psycopg.Cursor):
        cursor.execute(
            "INSERT INTO pedido (producto_id, cliente_id, cantidad) VALUES (%s, %s, %s)",
            (pedido.producto_id, pedido.cliente_id, pedido.cantidad)
        )
        return {"mensaje": "Pedido creado"}

    def modificar_pedido(self, id: int, pedido: Pedido, cursor: psycopg.Cursor):
        cursor.execute(
            "UPDATE pedido SET producto_id=%s, cliente_id=%s, cantidad=%s WHERE id=%s",
            (pedido.producto_id, pedido.cliente_id, pedido.cantidad, id)
        )
        return {"mensaje": "Pedido modificado"}

    def eliminar_pedido(self, id: int, cursor: psycopg.Cursor):
        cursor.execute("DELETE FROM pedido WHERE id=%s", (id,))
        return {"mensaje": "Pedido eliminado"}