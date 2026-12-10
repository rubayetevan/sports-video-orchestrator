from fastapi.testclient import TestClient

from sports_video_orchestrator.api import app


client = TestClient(app)


def test_posted_clip_appears_in_list():
    response = client.post(
        "/clips",
        json={"id": "c1", "duration_sec": 8.5, "label": "pass"},
    )
    assert response.status_code == 201

    listed = client.get("/clips")
    assert listed.status_code == 200
    assert listed.json() == [
        {"id": "c1", "duration_sec": 8.5, "label": "pass"}
    ]


def test_duplicate_clip_returns_conflict():
    payload = {"id": "c1", "duration_sec": 8.5, "label": "pass"}
    assert client.post("/clips", json=payload).status_code == 201

    duplicate = client.post("/clips", json=payload)
    assert duplicate.status_code == 409


def test_summarize_persisted_clips():
    first = client.post(
        "/clips",
        json={"id": "c1", "duration_sec": 8.5, "label": "pass"},
    )
    second = client.post(
        "/clips",
        json={"id": "c2", "duration_sec": 12.0, "label": "shot"},
    )
    assert first.status_code == 201
    assert second.status_code == 201

    response = client.get("/summarize")
    assert response.status_code == 200
    assert response.json() == {
        "total_clips": 2,
        "labelled_clips": 2,
        "unlabelled_clips": 0,
        "average_duration_sec": 10.25,
        "long_clip_ids": ["c2"],
    }


def test_summarize_without_persisted_clips_returns_not_found():
    response = client.get("/summarize")
    assert response.status_code == 404
