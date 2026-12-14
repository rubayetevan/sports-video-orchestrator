import os
from typing import Protocol

from google import genai
from google.genai import types
from pydantic import BaseModel, Field

from sports_video_orchestrator.session1 import Clip


class ClipAnalysis(BaseModel):
    summary: str
    tags: list[str]
    coaching_points: list[str]
    confidence: float = Field(ge=0.0, le=1.0)


class Analyser(Protocol):
    def analyse(self, clip: Clip) -> ClipAnalysis: ...


class GeminiAnalyser:
    def __init__(self, model: str = "gemini-2.5-flash") -> None:
        self._client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
        self._model = model

    def analyse(self, clip: Clip) -> ClipAnalysis:
        prompt = (
            "You are a sports video analyst. Analyse this clip metadata "
            "and return a structured analysis.\n"
            f"Clip id: {clip.id}\n"
            f"Duration seconds: {clip.duration_sec}\n"
            f"Label: {clip.label or 'unlabelled'}"
        )
        response = self._client.models.generate_content(
            model=self._model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ClipAnalysis,
            ),
        )
        if response.parsed is None:
            raise RuntimeError("Gemini returned no structured analysis")
        return response.parsed


class FakeAnalyser:
    def analyse(self, clip: Clip) -> ClipAnalysis:
        return ClipAnalysis(
            summary=f"Fake analysis for {clip.id}",
            tags=["fake"],
            coaching_points=["none"],
            confidence=1.0,
        )