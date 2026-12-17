import os
from sqlalchemy.ext.declarative import declarative_base

# Define the Base for SQLAlchemy models
Base = declarative_base()

# Rest of the code
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

# Use environment variable for flexibility and default to persistent storage
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:////var/data/plantmanager.db")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Enable foreign key constraints for SQLite
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency to get database session for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()