import os
from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

# ==========================================
# 1. Variables de Entorno (PostgreSQL / PgAdmin)
# ==========================================
DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", "tu_password")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "berdi_db")

# Si defines una URL completa en DATABASE_URL la tomará primero, 
# de lo contrario armará la cadena con los parámetros individuales.
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ==========================================
# 2. Inicialización del Engine y Sesión
# ==========================================
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ==========================================
# 3. Base Declarativa
# ==========================================
Base = declarative_base()


class Reserva(Base):
    __tablename__ = "reservas"  # Nombre de la tabla en PostgreSQL

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    fecha_hora = Column(DateTime, nullable=False)
    numero_mesa = Column(Integer, nullable=False)

# ==========================================
# 4. Métodos para FastAPI y Creación de BD
# ==========================================
def init_db():
    """Crea todas las tablas registradas en la base de datos PostgreSQL."""
    Base.metadata.create_all(bind=engine)
    print("Base de datos PostgreSQL inicializada correctamente.")

def get_db():
    """Generador de sesión para usar como dependencia en las rutas de FastAPI."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()