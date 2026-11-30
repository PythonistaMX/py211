import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# La ruta de la base se puede sustituir con FASTAPI_DATABASE_URL
# (por ejemplo, una SQLite temporal en las pruebas o en el cuaderno 08).
SQLALCHEMY_DATABASE_URL = os.environ.get(
    "FASTAPI_DATABASE_URL", "sqlite:///./sql_app.db"
)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
