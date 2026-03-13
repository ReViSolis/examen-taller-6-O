from domain.models import Orden
from domain.ports import OrdenRepository, EventPublisher
from typing import Optional

class OrdenUseCases:
    def __init__(self, repo: OrdenRepository, events: EventPublisher):
        self.repo   = repo
        self.events = events

    def crear(self, producto: str, cantidad: str) -> Orden:
        orden = Orden(producto=producto, cantidad=cantidad)
        creado  = self.repo.save(orden)
        self.events.publish(f"CREAR | id={creado.id} | producto={creado.producto} | cantidad={creado.cantidad}")
        return creado

    def listar(self) -> list[Orden]:
        return self.repo.find_all()

    def obtener(self, id: int) -> Optional[Orden]:
        return self.repo.find_by_id(id)

    def actualizar(self, id: int, producto: str, cantidad: str) -> Optional[Orden]:
        data = Orden(producto=producto, cantidad=cantidad)
        actualizado = self.repo.update(id, data)
        if actualizado:
            self.events.publish(f"MODIFICAR | id={id} | producto={producto} | cantidad={cantidad}")
        return actualizado

    def eliminar(self, id: int) -> bool:
        eliminado = self.repo.delete(id)
        if eliminado:
            self.events.publish(f"ELIMINAR | id={id}")
        return eliminado