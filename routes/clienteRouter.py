from fastapi import APIRouter, Depends
import psycopg
from models.models import Cliente
from managers.conexionManagerSupabase import getCursor
from managers.clienteManager import ClientesManager

router = APIRouter(prefix="/clientes", tags=["Clientes"])
manager = ClientesManager()

@router.get("/")
def obtener_clientes(cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_clientes(cursor)

@router.get("/{id}")
def obtener_cliente(id: int, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.obtener_cliente(id, cursor)

@router.post("/")
def crear_cliente(cliente: Cliente, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.crear_cliente(cliente, cursor)

@router.put("/{id}")
def modificar_cliente(id: int, updatedClient: Cliente, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.modificar_cliente(id, updatedClient.nombre, cursor)

@router.delete("/{id}")
def eliminar_cliente(id: int, cursor: psycopg.Cursor = Depends(getCursor)):
    return manager.eliminar_cliente(id, cursor)
