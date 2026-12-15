from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
import db.crud as crud
import schemas
import db.database as models
from db.database import get_db, init_db

# Inicializamos la base de datos creando las tablas si no existen
init_db()

app = FastAPI(title="Berdi Restaurant API")

@app.mount("/", staticFiles(directory='frontend', html=True), name='frontend')

@app.post("/citas/", response_model=schemas.CitaCreate, status_code=status.HTTP_201_CREATED)
def añadir_cita(cita: schemas.CitaCreate, db: Session = Depends(get_db)):
    """
    Crea una nueva cita recibiendo nombre, fecha_hora y numero_mesa.
    """
    nueva_cita = crud.crear_cita(
        db=db,
        nombre=cita.nombre,
        fecha_hora=cita.fecha_hora,
        numero_mesa=cita.numero_mesa
    )
    return nueva_cita

@app.delete("/citas/", status_code=status.HTTP_200_OK)
def eliminar_cita(cita: schemas.CitaDelete, db: Session = Depends(get_db)):
    """
    Elimina una cita buscando por numero_mesa y fecha_hora.
    """
    # Buscamos la cita que coincida con la mesa y la hora
    cita_db = db.query(models.Reserva).filter(
        models.Reserva.numero_mesa == cita.numero_mesa,
        models.Reserva.fecha_hora == cita.fecha_hora
    ).first()
    
    if not cita_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontró ninguna reserva para esa mesa en la fecha y hora indicadas."
        )
    
    # Llamamos a la función de crud que borra por ID
    exito = crud.eliminar_cita(db=db, cita_id=cita_db.id)
    
    if exito:
        return {"mensaje": "Cita eliminada correctamente."}
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Ocurrió un error al intentar eliminar la cita."
        )
