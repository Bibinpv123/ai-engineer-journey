from pathlib import Path


def word_frequency(path: str) -> dict[str, int]:
    text = Path(path).read_text()
    counts: dict[str, int] = {}
    for raw in text.split():
        word = raw.lower().strip(".,!?;:\"'()")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts

def group_by(items: list[dict], key: str) -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = {}
    for item in items:
        groups.setdefault(item[key], []).append(item)
    return groups


# Loops → comprehensions
nums = [1, 2, 3, 4, 5]
squares = [n * n for n in nums]                 # map
evens = [n for n in nums if n % 2 == 0]         # filter
lengths = {w: len(w) for w in ["ai", "agent"]}  # dict comprehension

# Tests (put these inside the if __name__ == "__main__": block)
people = [{"name": "Asha", "team": "web"}, {"name": "Ravi", "team": "ai"},
          {"name": "Meera", "team": "ai"}]
assert len(group_by(people, "team")["ai"]) == 2
assert squares == [1, 4, 9, 16, 25]
assert evens == [2, 4]
assert lengths == {"ai": 2, "agent": 5}
print("all tests passed")


if __name__ == "__main__":
    try:
        freq = word_frequency("week1/missing.txt")
    except FileNotFoundError as e:
        print(f"Could not read the file: {e.filename}. Check the path and try again.")
    else:
        print(freq)
        top = sorted(freq.items(), key=lambda kv: kv[1], reverse=True)[:5]
        print(top)

# run from the project root:
# uv run python week01/core.py