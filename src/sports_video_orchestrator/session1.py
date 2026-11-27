from dataclasses import dataclass
import json

@dataclass
class Clip:
    id: str
    duration_sec: float
    label: str | None
    
    
def summarize_clips(clips: list[Clip]) -> dict:
    total_clips = len(clips)
    labeled_clips = sum(1 for clip in clips if clip.label is not None)
    ublabeled_clips = total_clips - labeled_clips
    average_duration_sec = round((sum(clip.duration_sec for clip in clips) / total_clips),2) 
    longClipsIds = [clip.id for clip in clips if clip.duration_sec > 10.0]    
    return {
        "total_clips": total_clips,
        "labelled_clips": labeled_clips,
        "unlabelled_clips": ublabeled_clips,
        "average_duration_sec": average_duration_sec,
        "long_clip_ids": longClipsIds
    }
    
def main() -> None:
    clips = [
        Clip("c1", 8.5, "pass"),
        Clip("c2", 12.0, "shot"),
        Clip("c3", 15.5, None),
        Clip("c4", 22.0, "tackle"),
        Clip("c5", 9.0, None),
    ]
    long_clips = [clip for clip in clips if clip.duration_sec > 10.0]
    summary = summarize_clips(clips)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
    