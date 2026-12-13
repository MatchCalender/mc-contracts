from datetime import datetime

from pydantic import BaseModel, Field

FIXTURE_CHANGED = 'catalog.fixture.changed'


class FixtureChanged(BaseModel):
    fixture_id: int
    version: int
    sport_slug: str
    league_slug: str
    team_slugs: list[str]
    title: str | None = None
    event_type: str = 'game'
    kickoff_at: datetime
    ends_at: datetime | None = None
    status: str
    home_score: int | None = None
    away_score: int | None = None
    previous: dict | None = None
    changed: list[str] = Field(default_factory=list)
