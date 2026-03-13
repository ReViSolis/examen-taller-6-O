from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from domain.models import Orden as OrdenDomain
from domain.ports import OrdenRepository
from typing import Optional

engine = create_engine("mysql+pymysql://root:12345@127.0.0.1/rabbit?charset=utf8mb4")
Base   = declarative_base()

class OrdenORM(Base):
    __tablename__ = "Ordenes"
    id       = Column(Integer, primary_key=True, autoincrement=True)
    producto   = Column(String(100), nullable=False)
    cantidad    = Column(String(150), nullable=False, unique=True)

Base.metadata.create_all(engine)
Session = sessionmaker(engine)

class MySQLRepository(OrdenRepository):
    def __init__(self):
        self.session = Session()

    def _to_domain(self, orm: OrdenORM) -> OrdenDomain:
        return OrdenDomain(id=orm.id, producto=orm.producto, cantidad=orm.cantidad)

    def save(self, cliente: OrdenDomain) -> OrdenDomain:
        orm = OrdenORM(producto=cliente.producto, cantidad=cliente.cantidad)
        self.session.add(orm)
        self.session.commit()
        self.session.refresh(orm)
        return self._to_domain(orm)

    def find_all(self) -> list[OrdenDomain]:
        return [self._to_domain(c) for c in self.session.query(OrdenORM).all()]

    def find_by_id(self, id: int) -> Optional[OrdenDomain]:
        orm = self.session.query(OrdenORM).filter(OrdenORM.id == id).first()
        return self._to_domain(orm) if orm else None

    def update(self, id: int, data: OrdenDomain) -> Optional[OrdenDomain]:
        orm = self.session.query(OrdenORM).filter(OrdenORM.id == id).first()
        if orm:
            orm.producto, orm.cantidad = data.producto, data.cantidad
            self.session.commit()
            return self._to_domain(orm)
        return None

    def delete(self, id: int) -> bool:
        orm = self.session.query(OrdenORM).filter(OrdenORM.id == id).first()
        if orm:
            self.session.delete(orm)
            self.session.commit()
            return True
        return False
    
    def save(self, orden: OrdenDomain) -> OrdenDomain:
        try:
            orm = OrdenORM(producto=orden.producto, cantidad=orden.cantidad)
            self.session.add(orm)
            self.session.commit()
            self.session.refresh(orm)
            return self._to_domain(orm)
        except Exception as e:
            self.session.rollback()  # ← Limpia la sesión ante cualquier error
        raise e                  # ← Relanza para que FastAPI lo maneje