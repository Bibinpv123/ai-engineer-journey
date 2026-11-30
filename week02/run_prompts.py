from pathlib import Path
from llm import ask

for task in sorted(Path("prompts").iterdir()):
    if not task.is_dir():
        continue
    data = (task / "input.txt").read_text()
    out = [f"# {task.name}\n"]
    for version in ["naive", "improved"]:
        template = (task / f"{version}.txt").read_text()
        answer = ask("ollama", template.replace("{input}", data), model="qwen2.5:7b")
        out.append(f"## {version}\n{answer}\n")
    (task / "results.md").write_text("\n".join(out))
    print("done:", task.name)

# run: uv run python -m week02.run_prompts
