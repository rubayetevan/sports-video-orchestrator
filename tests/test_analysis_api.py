from fastapi.testclient import TestClient

from sports_video_orchestrator.analysis import FakeAnalyser
from sports_video_orchestrator.api import app, get_analyser

app.dependency_overrides[get_analyser] = lambda: FakeAnalyser()
client = TestClient(app)


def test_analyse_stored_clip():
    client.post("/clips", json={"id": "c1", "duration_sec": 8.5, "label": "pass"})
    response = client.post("/clips/c1/analyse")
    assert response.status_code == 200
    assert response.json() == {
        "summary": "Fake analysis for c1",
        "tags": ["fake"],
        "coaching_points": ["none"],
        "confidence": 1.0,
    }


def test_analyse_unknown_clip_404():
    response = client.post("/clips/nope/analyse")
    assert response.status_code == 404