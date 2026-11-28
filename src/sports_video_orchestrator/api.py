from fastapi import FastAPI
from pydantic import BaseModel, Field, PositiveInt

from sports_video_orchestrator.session1 import Clip, summarize_clips

class ClipIn(BaseModel):
    id: str
    duration_sec: float = Field(gt=0)
    label: str | None = None
    
class SummaryOut(BaseModel):
    total_clips: PositiveInt
    labelled_clips: PositiveInt
    unlabelled_clips: PositiveInt
    average_duration_sec: float = Field(gt=0)
    long_clip_ids: list[str]
    
    
app = FastAPI()

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/summarize", response_model=SummaryOut)
def summarize(clips_in: list[ClipIn]) -> SummaryOut:
    clips = [
        Clip(id=item.id, duration_sec=item.duration_sec, label=item.label)
        for item in clips_in
    ]
    result = summarize_clips(clips)
    return SummaryOut(**result)

    

    