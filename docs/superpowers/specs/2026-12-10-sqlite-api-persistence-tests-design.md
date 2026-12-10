# SQLite API Persistence Tests

## Goal

Verify clip persistence API behavior without requiring a running PostgreSQL
service. Tests use the same SQLAlchemy models and endpoints as production, with
`DATABASE_URL` selecting a throwaway SQLite database before application
modules are imported.

## Design

- Configure `tests/conftest.py` to set `DATABASE_URL` to
  `sqlite:///./test_svo.db` before importing the application database module.
- Create database tables once per test session and clear `ClipRow` before each
  test so test cases remain isolated.
- Export the database session factory as `SessionLocal` and use it consistently
  in the application dependency and test fixture.
- Ignore `test_svo.db` as a generated test artifact.
- Add four API tests: persist and list a clip; reject a duplicate ID with 409;
  summarize two persisted labeled clips as
  `{total_clips: 2, labelled_clips: 2, unlabelled_clips: 0,
  average_duration_sec: 10.25, long_clip_ids: ["c2"]}`; and return 404 when
  there are no stored clips.

## Validation and delivery

Run `uv run pytest -q`; all existing tests and the four new persistence tests
must pass without PostgreSQL. Commit the current session-6 persistence changes
with message `session 6: postgres persistence with docker compose` and push the
current branch.

## Scope

Keep the existing API and persistence implementation intact apart from the
session-factory naming needed for the fixture. Do not refactor unrelated code
or require a PostgreSQL service for the tests.
