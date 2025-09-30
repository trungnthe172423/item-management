from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}, pool_size=1000, max_overflow=1000, pool_timeout=10 
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
