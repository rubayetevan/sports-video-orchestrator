from fastapi.testclient import TestClient

from sports_video_orchestrator.api import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_summarize_clips():
    response = client.post(
        "/summarize",
        json=[
            {"id": "c1", "duration_sec": 8.5, "label": "pass"},
            {"id": "c2", "duration_sec": 12.0, "label": "shot"},
            {"id": "c3", "duration_sec": 15.5},
            {"id": "c4", "duration_sec": 22.0, "label": "tackle"},
            {"id": "c5", "duration_sec": 9.0},
        ],
    )

    assert response.status_code == 200
    assert response.json() == {
        "total_clips": 5,
        "labelled_clips": 3,
        "unlabelled_clips": 2,
        "average_duration_sec": 13.4,
        "long_clip_ids": ["c2", "c3", "c4"],
    }


def test_summarize_rejects_non_positive_duration():
    response = client.post(
        "/summarize",
        json=[{"id": "c1", "duration_sec": 0, "label": "pass"}],
    )

    assert response.status_code == 422


def test_summarize_rejects_non_numeric_duration():
    response = client.post(
        "/summarize",
        json=[{"id": "c1", "duration_sec": "ten", "label": "pass"}],
    )

    assert response.status_code == 422


def test_summarize_all_labelled_zero_unlabelled():
    response = client.post(
        "/summarize",
        json=[
            {"id": "c1", "duration_sec": 8.0, "label": "pass"},
            {"id": "c2", "duration_sec": 12.0, "label": "shot"},
        ],
    )

    assert response.status_code == 200
    assert response.json() == {
        "total_clips": 2,
        "labelled_clips": 2,
        "unlabelled_clips": 0,
        "average_duration_sec": 10.0,
        "long_clip_ids": ["c2"],
    }


def test_summarize_empty_list_rejected():
    client_without_exception_propagation = TestClient(
        app,
        raise_server_exceptions=False,
    )

    response = client_without_exception_propagation.post(
        "/summarize",
        json=[],
    )

    assert response.status_code == 422