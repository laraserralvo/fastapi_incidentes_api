from sqlalchemy import Column, Integer, String, Text
from fastapi_incidentes_api.database import Base

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150))
    descripcion = Column(Text)
    prioridad = Column(String(20))
    estado = Column(String(20))
