import json
from pathlib import Path

from mc_contracts import Envelope, FixtureChanged

out = Path(__file__).resolve().parent.parent / 'events'
out.mkdir(exist_ok=True)
schemas = {
    'envelope.v1.json': Envelope[dict].model_json_schema(),
    'catalog.fixture.changed.v1.json': FixtureChanged.model_json_schema(),
}
for name, schema in schemas.items():
    (out / name).write_text(json.dumps(schema, indent=2) + '\n')
