from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError

from app.config import settings  # <-- si tienes config.py (lo tienes)
# Si tu archivo se llama distinto, te lo adapto

# ---------------------------
# Construcción dinámica del URL desde tu .env
# ---------------------------

DATABASE_URL = (
    f"postgresql://{settings.postgres_user}:{settings.postgres_password}"
    f"@{settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}"
)

# ---------------------------
# Motor SQLAlchemy
# ---------------------------
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,        # reconexión automática
    pool_size=10,
    max_overflow=20
)

# ---------------------------
# Sesión para las peticiones API
# ---------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ---------------------------
# Dependencia FastAPI
# ---------------------------
def get_db():
    """
    Sesión de Base de Datos para cada request.
    FastAPI cierra la sesión automáticamente al final.
    """
    db = SessionLocal()
    try:
        yield db
    except SQLAlchemyError:
        db.rollback()
        raise
    finally:
        db.close()