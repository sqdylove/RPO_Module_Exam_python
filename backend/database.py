# Core DB and settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import logging
import os

# Import settings with fallback for script vs package execution
try:
	from .core.config import settings
except Exception:
	from core.config import settings

logger = logging.getLogger("nexus.database")

# Build primary DATABASE_URL from settings
DATABASE_URL = f"postgresql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

# Try to create engine for the configured DB; fallback to SQLite for local demo
try:
	engine = create_engine(DATABASE_URL)
	# simple test connection attempt (will not raise on some drivers until connect)
	conn = engine.connect()
	conn.close()
	logger.info("Connected to primary database engine")
except Exception as e:
	# fallback
	logger.exception("Primary database unavailable, falling back to SQLite: %s", e)
	sqlite_path = os.path.join(os.path.dirname(__file__), "nexus_local.db")
	sqlite_url = f"sqlite:///{sqlite_path}"
	engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)