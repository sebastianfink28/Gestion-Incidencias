import os
from typing import Literal
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

URL = os.getenv("DATABASE_URL", "sqlite:///incidencias.db")
engine = create_engine(URL)
Estado = Literal["abierta", "en_progreso", "resuelta"]


class Base(DeclarativeBase):
    pass


class Incidencia(Base):
    __tablename__ = "incidencias"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    descripcion: Mapped[str] = mapped_column(String(500))
    estado: Mapped[str] = mapped_column(String(20), default="abierta")


Base.metadata.create_all(engine)
app = FastAPI(title="Gestión de incidencias")


def get_db():
    with Session(engine) as db:
        yield db


class Nueva(BaseModel):
    titulo: str = Field(min_length=3, max_length=100)
    descripcion: str = Field(max_length=500)


class Cambio(BaseModel):
    estado: Estado


class Salida(Nueva):
    model_config = ConfigDict(from_attributes=True)
    id: int
    estado: Estado


def buscar(id: int, db: Session = Depends(get_db)):
    item = db.get(Incidencia, id)
    if not item:
        raise HTTPException(404, "Incidencia no encontrada")
    return item


@app.post("/incidencias", response_model=Salida, status_code=201)
def crear(datos: Nueva, db: Session = Depends(get_db)):
    item = Incidencia(**datos.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/incidencias", response_model=list[Salida])
def listar(estado: Estado | None = None, db: Session = Depends(get_db)):
    consulta = select(Incidencia).order_by(Incidencia.id)
    if estado:
        consulta = consulta.where(Incidencia.estado == estado)
    return db.scalars(consulta).all()


@app.get("/incidencias/{id}", response_model=Salida)
def obtener(item=Depends(buscar)):
    return item


@app.patch("/incidencias/{id}", response_model=Salida)
def actualizar(cambio: Cambio, item=Depends(buscar), db: Session = Depends(get_db)):
    item.estado = cambio.estado
    db.commit()
    db.refresh(item)
    return item


@app.delete("/incidencias/{id}", status_code=204)
def borrar(item=Depends(buscar), db: Session = Depends(get_db)):
    db.delete(item)
    db.commit()
