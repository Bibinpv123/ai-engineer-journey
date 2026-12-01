# week03/to_tool.py
import json

spec = json.load(open("week03/openapi.json"))
op = spec["paths"]["/tickets"]["get"]
params = op.get("parameters", [])

tool = {
    "type": "function",
    "function": {
        "name": op["operationId"],
        "description": op.get("description") or op.get("summary", ""),
        "parameters": {
            "type": "object",
            "properties": {p["name"]: p["schema"] for p in params},
            "required": [p["name"] for p in params if p.get("required")],
        },
    },
}
print(json.dumps(tool, indent=2))

# run: uv run python -m week03.to_tool
