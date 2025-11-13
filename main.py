from fastapi import FastAPI
from routes.clienteRouter import router as clienteRouter
from routes.productoRouter import router as productoRouter
from routes.pedidoRouter import router as pedidoRouter

app = FastAPI(title="API Completa Clientes/Productos/Pedidos")

app.include_router(clienteRouter)
app.include_router(productoRouter)
app.include_router(pedidoRouter)
