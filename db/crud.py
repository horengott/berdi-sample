from sqlalchemy.orm import Session
from datetime import datetime
from db.database import Reserva

def crear_cita(db: Session, nombre: str, fecha_hora: datetime, numero_mesa: int):
    """
    Crea una nueva reserva (cita) en la base de datos.
    """
    nueva_cita = Reserva(
        nombre=nombre,
        fecha_hora=fecha_hora,
        numero_mesa=numero_mesa
    )
    
    # Añadimos la instancia a la sesión
    db.add(nueva_cita)
    # Guardamos los cambios en la base de datos
    db.commit()
    # Refrescamos para obtener el ID generado y los datos actualizados
    db.refresh(nueva_cita)
    
    return nueva_cita


def eliminar_cita(db: Session, cita_id: int):
    """
    Busca una reserva por su ID y la elimina. 
    Devuelve True si se eliminó correctamente, False si no existía.
    """
    cita_a_eliminar = db.query(Reserva).filter(Reserva.id == cita_id).first()
    
    if cita_a_eliminar:
        db.delete(cita_a_eliminar)
        db.commit()
        return True
    
    return False
