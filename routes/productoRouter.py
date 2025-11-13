from fastapi import APIRouter, Depends
import psycopg
from models.models import Producto
from managers.conexionManagerSupabase import getCursor
from managers.productoManager import ProductosManager

router = APIRouter(prefix="/productos", tags=["Productos"])
manager = ProductosManager()

@router.get("/")
def obtener_productos(cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_productos(cursor)

@router.post("/")
def crear_producto(producto: Producto, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.crear_producto(producto, cursor)

@router.put("/{id}")
def modificar_producto(id: int, producto: Producto, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.modificar_producto(id, producto, cursor)

@router.delete("/{id}")
def eliminar_producto(id: int, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.eliminar_producto(id, cursor)
