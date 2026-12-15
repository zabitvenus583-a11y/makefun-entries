import os

ENTRY = "Morning! Coffee's on, keys are by the door, and that bedhead? Honestly, it's working. Go be brilliant — love you."

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
