from sports_video_orchestrator.session1 import Clip, summarize_clips


def test_summarize_clips_counts_labels_averages_durations_and_finds_long_clips():
    clips = [
        Clip(id="c1", duration_sec=8.5, label="pass"),
        Clip(id="c2", duration_sec=12.0, label=None),
    ]

    assert summarize_clips(clips) == {
        "total_clips": 2,
        "labelled_clips": 1,
        "unlabelled_clips": 1,
        "average_duration_sec": 10.25,
        "long_clip_ids": ["c2"],
    }
