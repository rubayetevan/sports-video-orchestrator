import os
from collections.abc import Generator
from sqlalchemy import Float, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker, Session

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql+psycopg://svo:svo@db:5432/svo",
)

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass


class ClipRow(Base):
    __tablename__ = "clips"
    
    id: Mapped[str] = mapped_column(String, primary_key=True)
    duration_sec: Mapped[float] = mapped_column(Float)
    label: Mapped[str | None] = mapped_column(String, nullable=True)
    
    
def init_db() -> None:
    Base.metadata.create_all(engine)


def get_db() -> Generator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()