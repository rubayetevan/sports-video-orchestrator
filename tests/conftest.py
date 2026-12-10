import os

os.environ["DATABASE_URL"] = "sqlite:///./test_svo.db"

import pytest
from sqlalchemy import delete

from sports_video_orchestrator.db import ClipRow, SessionLocal, init_db


@pytest.fixture(scope="session", autouse=True)
def create_tables():
    init_db()


@pytest.fixture(autouse=True)
def clear_clips():
    db = SessionLocal()
    db.execute(delete(ClipRow))
    db.commit()
    db.close()
    yield