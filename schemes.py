from pydantic import BaseModel
from datetime import datetime

# ==========================================
# Esquema para CREAR una cita
# ==========================================
class CitaCreate(BaseModel):
    nombre: str
    fecha_hora: datetime
    numero_mesa: int  # Lo añado porque tu modelo en base de datos y CRUD lo requieren obligatoriamente

    class Config:
        # Esto permite que Pydantic lea los datos directamente de los modelos de SQLAlchemy
        from_attributes = True

# ==========================================
# Esquema para ELIMINAR una cita
# ==========================================
class CitaDelete(BaseModel):
    numero_mesa: int
    fecha_hora: datetime