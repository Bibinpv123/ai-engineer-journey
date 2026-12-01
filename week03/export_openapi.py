# week03/export_openapi.py
import json
from week03.app import app

with open("week03/openapi.json", "w") as f:
    json.dump(app.openapi(), f, indent=2)
print("wrote week03/openapi.json")

# run: uv run python -m week03.export_openapi
