from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field, NonNegativeFloat, NonNegativeInt
from sports_video_orchestrator.session1 import Clip, summarize_clips
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sports_video_orchestrator.db import ClipRow, get_db, init_db
from sports_video_orchestrator.analysis import Analyser, ClipAnalysis, GeminiAnalyser

class ClipIn(BaseModel):
    id: str
    duration_sec: float = Field(gt=0)
    label: str | None = None
    
class ClipOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    duration_sec: float
    label: str | None = None
    
class SummaryOut(BaseModel):
    total_clips: NonNegativeInt
    labelled_clips: NonNegativeInt
    unlabelled_clips: NonNegativeInt
    average_duration_sec: NonNegativeFloat
    long_clip_ids: list[str] = Field(default_factory=list)
    
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    init_db()
    yield
    
app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/summarize", response_model=SummaryOut)
def summarize(clips_in: Annotated[list[ClipIn], Field(min_length=1)]) -> SummaryOut:
    clips = [
        Clip(id=item.id, duration_sec=item.duration_sec, label=item.label)
        for item in clips_in
    ]
    result = summarize_clips(clips)
    return SummaryOut(**result)

@app.post("/clips", response_model=ClipOut, status_code=201)
def create_clip(
    clip_in: ClipIn, db: Annotated[Session, Depends(get_db)]
) -> ClipRow:
    row = ClipRow(id=clip_in.id, duration_sec=clip_in.duration_sec, label=clip_in.label)
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="clip id already exists")
    db.refresh(row)
    return row

@app.get("/clips", response_model=list[ClipOut])
def list_clips(db: Annotated[Session, Depends(get_db)]) -> list[ClipRow]:
    return list(db.scalars(select(ClipRow).order_by(ClipRow.id)))

@app.get("/summarize", response_model=SummaryOut)
def summarize_stored(db: Annotated[Session, Depends(get_db)]) -> SummaryOut:
    rows = db.scalars(select(ClipRow)).all()
    if not rows:
        raise HTTPException(status_code=404, detail="no clips stored")
    clips = [
        Clip(id=r.id, duration_sec=r.duration_sec, label=r.label) for r in rows
    ]
    result = summarize_clips(clips)
    return SummaryOut(**result)


def get_analyser() -> Analyser:
    return GeminiAnalyser()


@app.post("/clips/{clip_id}/analyse", response_model=ClipAnalysis)
def analyse_clip(
    clip_id: str,
    db: Annotated[Session, Depends(get_db)],
    analyser: Annotated[Analyser, Depends(get_analyser)],
) -> ClipAnalysis:
    row = db.get(ClipRow, clip_id)
    if row is None:
        raise HTTPException(status_code=404, detail="clip not found")
    clip = Clip(id=row.id, duration_sec=row.duration_sec, label=row.label)
    return analyser.analyse(clip)
    