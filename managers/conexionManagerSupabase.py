import os
from typing import Generator
import psycopg
from dotenv import load_dotenv

load_dotenv()
# Ahora usamos la variable DATABASE
DATABASE = os.getenv("DATABASE")

def getCursor() -> Generator[psycopg.Cursor, None, None]:
    if not DATABASE:
        raise ValueError("No se encontró la variable de entorno DATABASE")
    
    conn = psycopg.connect(DATABASE, sslmode="require")
    cursor = conn.cursor()
    try:
        yield cursor
        conn.commit()
    finally:
        cursor.close()
        conn.close()
