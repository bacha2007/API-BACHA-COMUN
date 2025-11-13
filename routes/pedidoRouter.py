from fastapi import APIRouter, Depends
import psycopg
from models.models import Pedido
from managers.conexionManagerSupabase import getCursor
from managers.pedidoManager import PedidosManager

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])
manager = PedidosManager()

@router.get("/")
def obtener_pedidos(cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_pedidos(cursor)

@router.get("/{id}")
def obtener_pedido(id: int, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_pedido(id, cursor)

@router.get("/cliente/{nombre}")
def obtener_pedidos_por_cliente(nombre: str, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_pedidos_por_cliente(nombre, cursor)

@router.post("/")
def crear_pedido(pedido: Pedido, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.crear_pedido(pedido, cursor)


@router.put("/{id}")
def modificar_pedido(id: int, pedido: Pedido, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.modificar_pedido(id, pedido, cursor)

@router.delete("/{id}")
def eliminar_pedido(id: int, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.eliminar_pedido(id, cursor)

