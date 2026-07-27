from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uvicorn

app = FastAPI(title="Farmacia SaludTotal API", version="1.0.0")

# CRUD generico server-side (persistencia multi-dispositivo)
try:
    from app.routers import data as _data_router
    app.include_router(_data_router.router)
except Exception as _e:
    import logging; logging.getLogger('uvicorn').warning('data router: %s', _e)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Pydantic Models ───────────────────────────────────────────────────────────

class CategoriaBase(BaseModel):
    nombre: str
    descripcion: str
    icono: str
    activo: bool = True

class CategoriaCreate(CategoriaBase):
    pass

class Categoria(CategoriaBase):
    id: int

class ProductoBase(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    stock: int
    categoria_id: int
    imagen: str
    laboratorio: str
    principio_activo: str
    requiere_receta: bool
    activo: bool = True

class ProductoCreate(ProductoBase):
    pass

class Producto(ProductoBase):
    id: int

class UsuarioBase(BaseModel):
    nombre: str
    email: str
    password: str
    rol: str = "cliente"
    telefono: str
    direccion: str
    fecha_registro: str
    activo: bool = True

class UsuarioCreate(UsuarioBase):
    pass

class Usuario(UsuarioBase):
    id: int

class ItemPedido(BaseModel):
    producto_id: int
    cantidad: int
    precio_unitario: float

class PedidoBase(BaseModel):
    usuario_id: int
    estado: str = "pendiente"
    total: float
    direccion_envio: str
    fecha_pedido: str
    items: List[ItemPedido]

class PedidoCreate(PedidoBase):
    pass

class Pedido(PedidoBase):
    id: int

# ─── Seed Data ─────────────────────────────────────────────────────────────────

categorias_db: List[dict] = [
    {"id": 1, "nombre": "Analgésicos", "descripcion": "Medicamentos para aliviar el dolor y la fiebre", "icono": "💊", "activo": True},
    {"id": 2, "nombre": "Antibióticos", "descripcion": "Medicamentos para combatir infecciones bacterianas", "icono": "🦠", "activo": True},
    {"id": 3, "nombre": "Vitaminas y Suplementos", "descripcion": "Suplementos nutricionales, vitaminas y minerales", "icono": "🌿", "activo": True},
    {"id": 4, "nombre": "Dermatología", "descripcion": "Productos para el cuidado y tratamiento de la piel", "icono": "🧴", "activo": True},
    {"id": 5, "nombre": "Cardiovascular", "descripcion": "Medicamentos para el corazón y circulación sanguínea", "icono": "❤️", "activo": True},
    {"id": 6, "nombre": "Digestivo", "descripcion": "Medicamentos para problemas gastrointestinales", "icono": "🫃", "activo": True},
]

productos_db: List[dict] = [
    {
        "id": 1, "nombre": "Paracetamol 500mg x 20 Tab", "descripcion": "Analgésico y antipirético de uso general. Indicado para dolores leves a moderados y reducción de fiebre.",
        "precio": 4.50, "stock": 150, "categoria_id": 1,
        "imagen": "https://placehold.co/300x300/e8f5e9/2e7d32?text=Paracetamol",
        "laboratorio": "Genfar", "principio_activo": "Paracetamol", "requiere_receta": False, "activo": True
    },
    {
        "id": 2, "nombre": "Ibuprofeno 400mg x 20 Tab", "descripcion": "Antiinflamatorio no esteroideo para el alivio del dolor, inflamación y fiebre.",
        "precio": 6.80, "stock": 120, "categoria_id": 1,
        "imagen": "https://placehold.co/300x300/e3f2fd/1565c0?text=Ibuprofeno",
        "laboratorio": "Bayer", "principio_activo": "Ibuprofeno", "requiere_receta": False, "activo": True
    },
    {
        "id": 3, "nombre": "Amoxicilina 500mg x 21 Cap", "descripcion": "Antibiótico de amplio espectro indicado para infecciones del tracto respiratorio, urinario y piel.",
        "precio": 12.90, "stock": 80, "categoria_id": 2,
        "imagen": "https://placehold.co/300x300/fce4ec/880e4f?text=Amoxicilina",
        "laboratorio": "Pfizer", "principio_activo": "Amoxicilina Trihidrato", "requiere_receta": True, "activo": True
    },
    {
        "id": 4, "nombre": "Vitamina C 1000mg x 30 Tab", "descripcion": "Suplemento de vitamina C efervescente para el fortalecimiento del sistema inmunológico.",
        "precio": 8.50, "stock": 200, "categoria_id": 3,
        "imagen": "https://placehold.co/300x300/fff9c4/f57f17?text=Vitamina+C",
        "laboratorio": "Redoxon", "principio_activo": "Ácido Ascórbico", "requiere_receta": False, "activo": True
    },
    {
        "id": 5, "nombre": "Crema Eucerin Hidratante 250ml", "descripcion": "Crema corporal intensiva para piel seca y muy seca. Fórmula enriquecida con urea y ceramidas.",
        "precio": 22.00, "stock": 60, "categoria_id": 4,
        "imagen": "https://placehold.co/300x300/e8eaf6/283593?text=Eucerin",
        "laboratorio": "Eucerin", "principio_activo": "Urea 5%, Ceramidas", "requiere_receta": False, "activo": True
    },
    {
        "id": 6, "nombre": "Losartán 50mg x 30 Tab", "descripcion": "Antihipertensivo antagonista de los receptores de angiotensina II para el control de la presión arterial.",
        "precio": 15.30, "stock": 90, "categoria_id": 5,
        "imagen": "https://placehold.co/300x300/fbe9e7/bf360c?text=Losartan",
        "laboratorio": "MK", "principio_activo": "Losartán Potásico", "requiere_receta": True, "activo": True
    },
    {
        "id": 7, "nombre": "Omeprazol 20mg x 14 Cap", "descripcion": "Inhibidor de la bomba de protones para el tratamiento de la acidez, reflujo gastroesofágico y úlceras.",
        "precio": 9.70, "stock": 110, "categoria_id": 6,
        "imagen": "https://placehold.co/300x300/e0f7fa/006064?text=Omeprazol",
        "laboratorio": "Sanofi", "principio_activo": "Omeprazol", "requiere_receta": False, "activo": True
    },
    {
        "id": 8, "nombre": "Complejo B x 60 Tab", "descripcion": "Complejo de vitaminas del grupo B para el metabolismo energético y el sistema nervioso.",
        "precio": 11.20, "stock": 175, "categoria_id": 3,
        "imagen": "https://placehold.co/300x300/f3e5f5/4a148c?text=Complejo+B",
        "laboratorio": "Revital", "principio_activo": "Vitaminas B1, B6, B12", "requiere_receta": False, "activo": True
    },
]

usuarios_db: List[dict] = [
    {
        "id": 1, "nombre": "Admin SaludTotal", "email": "admin@saludtotal.com",
        "password": "$2b$12$hashed_admin_password_here", "rol": "admin",
        "telefono": "+57 310 000 0001", "direccion": "Calle 100 #15-20, Bogotá",
        "fecha_registro": "2024-01-01", "activo": True
    },
    {
        "id": 2, "nombre": "María García Pérez", "email": "maria.garcia@email.com",
        "password": "$2b$12$hashed_maria_password_here", "rol": "cliente",
        "telefono": "+57 320 123 4567", "direccion": "Carrera 15 #80-25, Apt 301, Bogotá",
        "fecha_registro": "2024-03-15", "activo": True
    },
    {
        "id": 3, "nombre": "Carlos Rodríguez Mora", "email": "carlos.rodriguez@email.com",
        "password": "$2b$12$hashed_carlos_password_here", "rol": "cliente",
        "telefono": "+57 315 987 6543", "direccion": "Avenida 68 #45-12, Bogotá",
        "fecha_registro": "2024-04-20", "activo": True
    },
    {
        "id": 4, "nombre": "Ana López Vargas", "email": "ana.lopez@email.com",
        "password": "$2b$12$hashed_ana_password_here", "rol": "cliente",
        "telefono": "+57 301 456 7890", "direccion": "Calle 72 #50-30, Medellín",
        "fecha_registro": "2024-05-10", "activo": True
    },
    {
        "id": 5, "nombre": "Jorge Martínez Silva", "email": "jorge.martinez@saludtotal.com",
        "password": "$2b$12$hashed_jorge_password_here", "rol": "farmaceutico",
        "telefono": "+57 312 345 6789", "direccion": "Carrera 30 #25-60, Cali",
        "fecha_registro": "2024-02-28", "activo": True
    },
]

pedidos_db: List[dict] = [
    {
        "id": 1, "usuario_id": 2, "estado": "entregado", "total": 32.20,
        "direccion_envio": "Carrera 15 #80-25, Apt 301, Bogotá",
        "fecha_pedido": "2025-06-01",
        "items": [
            {"producto_id": 1, "cantidad": 2, "precio_unitario": 4.50},
            {"producto_id": 4, "cantidad": 1, "precio_unitario": 8.50},
            {"producto_id": 7, "cantidad": 1, "precio_unitario": 9.70},
        ]
    },
    {
        "id": 2, "usuario_id": 3, "estado": "enviado", "total": 28.20,
        "direccion_envio": "Avenida 68 #45-12, Bogotá",
        "fecha_pedido": "2025-06-10",
        "items": [
            {"producto_id": 2, "cantidad": 2, "precio_unitario": 6.80},
            {"producto_id": 8, "cantidad": 1, "precio_unitario": 11.20},
        ]
    },
    {
        "id": 3, "usuario_id": 4, "estado": "procesando", "total": 50.20,
        "direccion_envio": "Calle 72 #50-30, Medellín",
        "fecha_pedido": "2025-06-15",
        "items": [
            {"producto_id": 3, "cantidad": 1, "precio_unitario": 12.90},
            {"producto_id": 6, "cantidad": 1, "precio_unitario": 15.30},
            {"producto_id": 5, "cantidad": 1, "precio_unitario": 22.00},
        ]
    },
    {
        "id": 4, "usuario_id": 2, "estado": "pendiente", "total": 19.40,
        "direccion_envio": "Carrera 15 #80-25, Apt 301, Bogotá",
        "fecha_pedido": "2025-07-20",
        "items": [
            {"producto_id": 7, "cantidad": 2, "precio_unitario": 9.70},
        ]
    },
    {
        "id": 5, "usuario_id": 5, "estado": "cancelado", "total": 42.80,
        "direccion_envio": "Carrera 30 #25-60, Cali",
        "fecha_pedido": "2025-06-05",
        "items": [
            {"producto_id": 3, "cantidad": 2, "precio_unitario": 12.90},
            {"producto_id": 4, "cantidad": 2, "precio_unitario": 8.50},
        ]
    },
]

# ─── ID Counters ───────────────────────────────────────────────────────────────

categoria_counter = max(c["id"] for c in categorias_db) + 1
producto_counter = max(p["id"] for p in productos_db) + 1
usuario_counter = max(u["id"] for u in usuarios_db) + 1
pedido_counter = max(p["id"] for p in pedidos_db) + 1

# ─── Root ──────────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {
        "api": "Farmacia SaludTotal",
        "version": "1.0.0",
        "endpoints": ["/categorias", "/productos", "/usuarios", "/pedidos"],
        "docs": "/docs",
    }

@app.get("/stats")
def stats():
    return {
        "total_categorias": len(categorias_db),
        "total_productos": len(productos_db),
        "total_usuarios": len(usuarios_db),
        "total_pedidos": len(pedidos_db),
        "pedidos_por_estado": {
            estado: len([p for p in pedidos_db if p["estado"] == estado])
            for estado in ["pendiente", "procesando", "enviado", "entregado", "cancelado"]
        },
        "productos_sin_stock": len([p for p in productos_db if p["stock"] == 0]),
        "ingresos_totales": round(
            sum(p["total"] for p in pedidos_db if p["estado"] == "entregado"), 2
        ),
    }

# ─── Categorias CRUD ───────────────────────────────────────────────────────────

@app.get("/categorias", response_model=List[dict], tags=["Categorias"])
def get_categorias(activo: Optional[bool] = None):
    if activo is not None:
        return [c for c in categorias_db if c["activo"] == activo]
    return categorias_db

@app.get("/categorias/{categoria_id}", response_model=dict, tags=["Categorias"])
def get_categoria(categoria_id: int):
    for cat in categorias_db:
        if cat["id"] == categoria_id:
            return cat
    raise HTTPException(status_code=404, detail=f"Categoría con id {categoria_id} no encontrada")

@app.post("/categorias", response_model=dict, status_code=201, tags=["Categorias"])
def create_categoria(categoria: CategoriaCreate):
    global categoria_counter
    for c in categorias_db:
        if c["nombre"].lower() == categoria.nombre.lower():
            raise HTTPException(status_code=400, detail="Ya existe una categoría con ese nombre")
    new_cat = {"id": categoria_counter, **categoria.dict()}
    categoria_counter += 1
    categorias_db.append(new_cat)
    return new_cat

@app.put("/categorias/{categoria_id}", response_model=dict, tags=["Categorias"])
def update_categoria(categoria_id: int, categoria: CategoriaCreate):
    for i, cat in enumerate(categorias_db):
        if cat["id"] == categoria_id:
            categorias_db[i] = {"id": categoria_id, **categoria.dict()}
            return categorias_db[i]
    raise HTTPException(status_code=404, detail=f"Categoría con id {categoria_id} no encontrada")

@app.delete("/categorias/{categoria_id}", tags=["Categorias"])
def delete_categoria(categoria_id: int):
    for i, cat in enumerate(categorias_db):
        if cat["id"] == categoria_id:
            categorias_db.pop(i)
            return {"message": f"Categoría {categoria_id} eliminada correctamente"}
    raise HTTPException(status_code=404, detail=f"Categoría con id {categoria_id} no encontrada")

# ─── Productos CRUD ────────────────────────────────────────────────────────────

@app.get("/productos", response_model=List[dict], tags=["Productos"])
def get_productos(
    categoria_id: Optional[int] = None,
    requiere_receta: Optional[bool] = None,
    activo: Optional[bool] = None,
    search: Optional[str] = None,
):
    result = productos_db
    if categoria_id is not None:
        result = [p for p in result if p["categoria_id"] == categoria_id]
    if requiere_receta is not None:
        result = [p for p in result if p["requiere_receta"] == requiere_receta]
    if activo is not None:
        result = [p for p in result if p["activo"] == activo]
    if search:
        term = search.lower()
        result = [
            p for p in result
            if term in p["nombre"].lower()
            or term in p["descripcion"].lower()
            or term in p["laboratorio"].lower()
            or term in p["principio_activo"].lower()
        ]
    return result

@app.get("/productos/{producto_id}", response_model=dict, tags=["Productos"])
def get_producto(producto_id: int):
    for p in productos_db:
        if p["id"] == producto_id:
            return p
    raise HTTPException(status_code=404, detail=f"Producto con id {producto_id} no encontrado")

@app.post("/productos", response_model=dict, status_code=201, tags=["Productos"])
def create_producto(producto: ProductoCreate):
    global producto_counter
    categoria_ids = [c["id"] for c in categorias_db]
    if producto.categoria_id not in categoria_ids:
        raise HTTPException(status_code=400, detail=f"La categoría {producto.categoria_id} no existe")
    new_p = {"id": producto_counter, **producto.dict()}
    producto_counter += 1
    productos_db.append(new_p)
    return new_p

@app.put("/productos/{producto_id}", response_model=dict, tags=["Productos"])
def update_producto(producto_id: int, producto: ProductoCreate):
    categoria_ids = [c["id"] for c in categorias_db]
    if producto.categoria_id not in categoria_ids:
        raise HTTPException(status_code=400, detail=f"La categoría {producto.categoria_id} no existe")
    for i, p in enumerate(productos_db):
        if p["id"] == producto_id:
            productos_db[i] = {"id": producto_id, **producto.dict()}
            return productos_db[i]
    raise HTTPException(status_code=404, detail=f"Producto con id {producto_id} no encontrado")

@app.patch("/productos/{producto_id}/stock", response_model=dict, tags=["Productos"])
def update_stock(producto_id: int, cantidad: int):
    for i, p in enumerate(productos_db):
        if p["id"] == producto_id:
            nuevo_stock = p["stock"] + cantidad
            if nuevo_stock < 0:
                raise HTTPException(status_code=400, detail="Stock insuficiente para realizar la operación")
            productos_db[i]["stock"] = nuevo_stock
            return productos_db[i]
    raise HTTPException(status_code=404, detail=f"Producto con id {producto_id} no encontrado")

@app.delete("/productos/{producto_id}", tags=["Productos"])
def delete_producto(producto_id: int):
    for i, p in enumerate(productos_db):
        if p["id"] == producto_id:
            productos_db.pop(i)
            return {"message": f"Producto {producto_id} eliminado correctamente"}
    raise HTTPException(status_code=404, detail=f"Producto con id {producto_id} no encontrado")

# ─── Usuarios CRUD ─────────────────────────────────────────────────────────────

@app.get("/usuarios", response_model=List[dict], tags=["Usuarios"])
def get_usuarios(rol: Optional[str] = None, activo: Optional[bool] = None):
    result = usuarios_db
    if rol is not None:
        result = [u for u in result if u["rol"] == rol]
    if activo is not None:
        result = [u for u in result if u["activo"] == activo]
    return [
        {k: v for k, v in u.items() if k != "password"}
        for u in result
    ]

@app.get("/usuarios/{usuario_id}", response_model=dict, tags=["Usuarios"])
def get_usuario(usuario_id: int):
    for u in usuarios_db:
        if u["id"] == usuario_id:
            return {k: v for k, v in u.items() if k != "password"}
    raise HTTPException(status_code=404, detail=f"Usuario con id {usuario_id} no encontrado")

@app.post("/usuarios", response_model=dict, status_code=201, tags=["Usuarios"])
def create_usuario(usuario: UsuarioCreate):
    global usuario_counter
    for u in usuarios_db:
        if u["email"].lower() == usuario.email.lower():
            raise HTTPException(status_code=400, detail="El email ya se encuentra registrado")
    roles_validos = ["admin", "cliente", "farmaceutico"]
    if usuario.rol not in roles_validos:
        raise HTTPException(status_code=400, detail=f"Rol inválido. Roles permitidos: {roles_validos}")
    new_u = {"id": usuario_counter, **usuario.dict()}
    usuario_counter += 1
    usuarios_db.append(new_u)
    return {k: v for k, v in new_u.items() if k != "password"}

@app.put("/usuarios/{usuario_id}", response_model=dict, tags=["Usuarios"])
def update_usuario(usuario_id: int, usuario: UsuarioCreate):
    for u in usuarios_db:
        if u["email"].lower() == usuario.email.lower() and u["id"] != usuario_id:
            raise HTTPException(status_code=400, detail="El email ya está en uso por otro usuario")
    roles_validos = ["admin", "cliente", "farmaceutico"]
    if usuario.rol not in roles_validos:
        raise HTTPException(status_code=400, detail=f"Rol inválido. Roles permitidos: {roles_validos}")
    for i, u in enumerate(usuarios_db):
        if u["id"] == usuario_id:
            usuarios_db[i] = {"id": usuario_id, **usuario.dict()}
            return {k: v for k, v in usuarios_db[i].items() if k != "password"}
    raise HTTPException(status_code=404, detail=f"Usuario con id {usuario_id} no encontrado")

@app.delete("/usuarios/{usuario_id}", tags=["Usuarios"])
def delete_usuario(usuario_id: int):
    for i, u in enumerate(usuarios_db):
        if u["id"] == usuario_id:
            usuarios_db.pop(i)
            return {"message": f"Usuario {usuario_id} eliminado correctamente"}
    raise HTTPException(status_code=404, detail=f"Usuario con id {usuario_id} no encontrado")

# ─── Pedidos CRUD ──────────────────────────────────────────────────────────────

ESTADOS_VALIDOS = ["pendiente", "procesando", "enviado", "entregado", "cancelado"]

@app.get("/pedidos", response_model=List[dict], tags=["Pedidos"])
def get_pedidos(
    usuario_id: Optional[int] = None,
    estado: Optional[str] = None,
):
    result = pedidos_db
    if usuario_id is not None:
        result = [p for p in result if p["usuario_id"] == usuario_id]
    if estado is not None:
        if estado not in ESTADOS_VALIDOS:
            raise HTTPException(status_code=400, detail=f"Estado inválido. Estados válidos: {ESTADOS_VALIDOS}")
        result = [p for p in result if p["estado"] == estado]
    return result

@app.get("/pedidos/{pedido_id}", response_model=dict, tags=["Pedidos"])
def get_pedido(pedido_id: int):
    for p in pedidos_db:
        if p["id"] == pedido_id:
            return p
    raise HTTPException(status_code=404, detail=f"Pedido con id {pedido_id} no encontrado")

@app.post("/pedidos", response_model=dict, status_code=201, tags=["Pedidos"])
def create_pedido(pedido: PedidoCreate):
    global pedido_counter
    usuario_ids = [u["id"] for u in usuarios_db]
    if pedido.usuario_id not in usuario_ids:
        raise HTTPException(status_code=400, detail=f"El usuario {pedido.usuario_id} no existe")
    if pedido.estado not in ESTADOS_VALIDOS:
        raise HTTPException(status_code=400, detail=f"Estado inválido. Estados válidos: {ESTADOS_VALIDOS}")
    if not pedido.items:
        raise HTTPException(status_code=400, detail="El pedido debe contener al menos un ítem")
    producto_ids = [p["id"] for p in productos_db]
    for item in pedido.items:
        if item.producto_id not in producto_ids:
            raise HTTPException(status_code=400, detail=f"El producto {item.producto_id} no existe")
        if item.cantidad <= 0:
            raise HTTPException(status_code=400, detail=f"La cantidad del producto {item.producto_id} debe ser mayor a 0")
    new_p = {
        "id": pedido_counter,
        **pedido.dict(),
        "items": [item.dict() for item in pedido.items],
    }
    pedido_counter += 1
    pedidos_db.append(new_p)
    return new_p

@app.put("/pedidos/{pedido_id}", response_model=dict, tags=["Pedidos"])
def update_pedido(pedido_id: int, pedido: PedidoCreate):
    usuario_ids = [u["id"] for u in usuarios_db]
    if pedido.usuario_id not in usuario_ids:
        raise HTTPException(status_code=400, detail=f"El usuario {pedido.usuario_id} no existe")
    if pedido.estado not in ESTADOS_VALIDOS:
        raise HTTPException(status_code=400, detail=f"Estado inválido. Estados válidos: {ESTADOS_VALIDOS}")
    for i, p in enumerate(pedidos_db):
        if p["id"] == pedido_id:
            pedidos_db[i] = {
                "id": pedido_id,
                **pedido.dict(),
                "items": [item.dict() for item in pedido.items],
            }
            return pedidos_db[i]
    raise HTTPException(status_code=404, detail=f"Pedido con id {pedido_id} no encontrado")

@app.patch("/pedidos/{pedido_id}/estado", response_model=dict, tags=["Pedidos"])
def update_estado_pedido(pedido_id: int, estado: str):
    if estado not in ESTADOS_VALIDOS:
        raise HTTPException(status_code=400, detail=f"Estado inválido. Estados válidos: {ESTADOS_VALIDOS}")
    for i, p in enumerate(pedidos_db):
        if p["id"] == pedido_id:
            pedidos_db[i]["estado"] = estado
            return pedidos_db[i]
    raise HTTPException(status_code=404, detail=f"Pedido con id {pedido_id} no encontrado")

@app.delete("/pedidos/{pedido_id}", tags=["Pedidos"])
def delete_pedido(pedido_id: int):
    for i, p in enumerate(pedidos_db):
        if p["id"] == pedido_id:
            if p["estado"] in ["enviado", "entregado"]:
                raise HTTPException(
                    status_code=400,
                    detail=f"No se puede eliminar un pedido en estado '{p['estado']}'"
                )
            pedidos_db.pop(i)
            return {"message": f"Pedido {pedido_id} eliminado correctamente"}
    raise HTTPException(status_code=404, detail=f"Pedido con id {pedido_id} no encontrado")

# ─── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)