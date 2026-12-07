from typing import Annotated

from fastapi import FastAPI
from pydantic import BaseModel, Field, NonNegativeFloat, NonNegativeInt

from sports_video_orchestrator.session1 import Clip, summarize_clips

class ClipIn(BaseModel):
    id: str
    duration_sec: float = Field(gt=0)
    label: str | None = None
    
class SummaryOut(BaseModel):
    total_clips: NonNegativeInt
    labelled_clips: NonNegativeInt
    unlabelled_clips: NonNegativeInt
    average_duration_sec: NonNegativeFloat
    long_clip_ids: list[str] = Field(default_factory=list)
    
    
app = FastAPI()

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

    

    