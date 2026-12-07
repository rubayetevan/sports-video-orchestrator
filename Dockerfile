FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
COPY src ./src
RUN uv sync --frozen --no-dev
CMD [".venv/bin/uvicorn", "sports_video_orchestrator.api:app", "--host", "0.0.0.0", "--port", "8000"]