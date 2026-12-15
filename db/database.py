import os
from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv

load_dotenv()

  
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DB_URL = os.getenv("DATABASE_URL", f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class Reserva(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    fecha_hora = Column(DateTime, nullable=False)
    numero_mesa = Column(Integer, nullable=False)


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
