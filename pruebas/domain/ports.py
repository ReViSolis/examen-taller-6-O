from abc import ABC, abstractmethod
from typing import Optional
from domain.models import Orden

# Puerto de salida → repositorio de datos
class OrdenRepository(ABC):
    @abstractmethod
    def save(self, orden: Orden) -> Orden: ...

    @abstractmethod
    def find_all(self) -> list[Orden]: ...

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[Orden]: ...

    @abstractmethod
    def update(self, id: int, data: Orden) -> Optional[Orden]: ...

    @abstractmethod
    def delete(self, id: int) -> bool: ...

# Puerto de salida → mensajería
class EventPublisher(ABC):
    @abstractmethod
    def publish(self, message: str) -> bool: ...