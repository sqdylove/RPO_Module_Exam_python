from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

# Support running as package (uvicorn backend.main:app) and as script (uvicorn main:app)
try:
    from .database import engine, SessionLocal
    from .core.logging_config import logger
except Exception:
    from database import engine, SessionLocal
    from core.logging_config import logger
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from fastapi.openapi.docs import get_swagger_ui_html

Base = declarative_base()


class Incident(Base):
    __tablename__ = "incidents"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    status = Column(String, default="open")


Base.metadata.create_all(bind=engine)

app = FastAPI(title="NexusMonitor API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/api/incidents")
def get_incidents(db: Session = Depends(get_db)):
    logger.info("Запрос списка инцидентов")
    try:
        rows = db.query(Incident).all()
        data = [{"id": r.id, "title": r.title, "status": r.status} for r in rows]
        return {"status": "success", "data": data}
    except Exception as e:
        logger.exception("Ошибка при запросе инцидентов: %s", e)
        raise HTTPException(status_code=500, detail="Internal Server Error")


@app.get("/swagger", include_in_schema=False)
def swagger_ui():
    return get_swagger_ui_html(openapi_url=app.openapi_url, title="NexusMonitor - Swagger UI")


@app.get("/")
def root():
    return {"status": "ok", "service": "NexusMonitor API"}
