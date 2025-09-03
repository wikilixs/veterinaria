from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "API de Veterinaria funcionando"}

# Aquí se incluirán los routers de cada entidad

from .routers import veterinaria
app.include_router(veterinaria.router)

from .routers import veterinario, usuario, mascota, adopcion, consulta, producto, carrito, carrito_producto
app.include_router(veterinario.router)
app.include_router(usuario.router)
app.include_router(mascota.router)
app.include_router(adopcion.router)
app.include_router(consulta.router)
app.include_router(producto.router)
app.include_router(carrito.router)
app.include_router(carrito_producto.router)

# Router de reportes
from .routers import reportes
app.include_router(reportes.router)
