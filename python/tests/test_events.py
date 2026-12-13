from datetime import datetime, timezone

from mc_contracts import FIXTURE_CHANGED, Envelope, FixtureChanged


def test_roundtrip():
    data = FixtureChanged(
        fixture_id=1,
        version=3,
        sport_slug='hockey',
        league_slug='shl',
        team_slugs=['frolunda-hc', 'farjestad-bk'],
        kickoff_at=datetime(2026, 12, 12, 17, 0, tzinfo=timezone.utc),
        status='scheduled',
    )
    event = Envelope[FixtureChanged](type=FIXTURE_CHANGED, producer='catalog', key='fixture:1', data=data)
    parsed = Envelope[FixtureChanged].model_validate_json(event.model_dump_json())
    assert parsed.data.fixture_id == 1
    assert parsed.type == 'catalog.fixture.changed'
