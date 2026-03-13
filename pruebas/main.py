from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from application.use_cases import OrdenUseCases
from infrastructure.db_adapter import MySQLRepository
from infrastructure.rabbit_adapter import RabbitMQPublisher
from infrastructure.files import File

app = FastAPI()
file_logger = File()

# Inyección de dependencias
use_cases = OrdenUseCases(
    repo=MySQLRepository(),
    events=RabbitMQPublisher()
)

class ClienteSchema(BaseModel):
    producto: str; cantidad: str

@app.get('/')
def root():
    return {'Server': 'Running', 'Status': 'Ok'}

@app.post("/clientes")
def crear(data: ClienteSchema):
    try:
        cliente = use_cases.crear(data.producto, data.cantidad)
        file_logger.log(cliente.__dict__)
        return {"status": "ok", "cliente": cliente}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.get("/clientes")
def listar():
    return {"status": "ok", "clientes": use_cases.listar()}

@app.get("/clientes/{id}")
def obtener(id: int):
    c = use_cases.obtener(id)
    if not c: raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "cliente": c}

@app.put("/clientes/{id}")
def actualizar(id: int, data: ClienteSchema):
    c = use_cases.actualizar(id, data.producto, data.cantidad)
    if not c: raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "message": f"Cliente {id} actualizado"}

@app.delete("/clientes/{id}")
def eliminar(id: int):
    if not use_cases.eliminar(id):
        raise HTTPException(404, "Cliente no encontrado")
    return {"status": "ok", "message": f"Cliente {id} eliminado"}