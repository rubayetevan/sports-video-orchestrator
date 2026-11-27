from dataclasses import dataclass
import json

@dataclass
class Clip:
    id: str
    duration_sec: float
    label: str | None
    
@dataclass
class ClipSummary:
    total_clips: int
    labeled_clips: int
    ublabeled_clips: int
    average_duration_sec: float
    longClipsIds: list[str]
    
    
def summarize_clips(clips: list[Clip]) -> ClipSummary:
    total_clips = len(clips)
    labeled_clips = sum(1 for clip in clips if clip.label is not None)
    unlabeled_clips = total_clips - labeled_clips
    average_duration_sec = sum(clip.duration_sec for clip in clips) / total_clips  
    longClipsIds = [clip.id for clip in clips if clip.duration_sec > 10.0]    
    return ClipSummary(
        total_clips=total_clips,
        labeled_clips=labeled_clips,
        ublabeled_clips=unlabeled_clips,
        average_duration_sec=average_duration_sec,
        longClipsIds=longClipsIds
    )
    
class Session1:
    clips: list[Clip] = [Clip("c1", 8.5, "pass"), Clip("c2", 12.0, "shot"), Clip("c3", 15.5, None), Clip("c4", 22.0, "tackle"),Clip("c5", 9.0, None)]
    long_clips: list[Clip] = [clip for clip in clips if clip.duration_sec > 10.0]
    summary: ClipSummary = summarize_clips(clips)
    print(json.dumps(summary.__dict__, indent=2))
    