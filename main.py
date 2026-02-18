from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import fastapi_incidentes_api.models as models, fastapi_incidentes_api.schemas as schemas
from fastapi_incidentes_api.database import engine, get_db
from fastapi_incidentes_api.auth import crear_token, verificar_token, usuario_fake

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/login")
def login(username: str, password: str):

    if username == usuario_fake["username"] and password == usuario_fake["password"]:
        token = crear_token({"sub": username})
        return {"access_token": token}

    raise HTTPException(status_code=401, detail="Credenciales incorrectas")


@app.get("/incidencias", response_model=list[schemas.Incidencia])
def obtener_incidencias(db: Session = Depends(get_db)):
    return db.query(models.Incidencia).all()


@app.post("/incidencias")
def crear_incidencia(
    incidencia: schemas.IncidenciaCreate,
    db: Session = Depends(get_db),
    user = Depends(verificar_token)
):
    nueva = models.Incidencia(**incidencia.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


@app.get("/protegido")
def protegido(user = Depends(verificar_token)):
    return {"usuario": user["sub"]}
