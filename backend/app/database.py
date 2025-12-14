from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base


# DATABASE_URL: str  = "postgresql+psycopg2://user:password@localhost/poster"

database_url: str = "sqlite:///./db.sqlite"
DATABASE_URL: str = ""

engine = create_engine(database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
