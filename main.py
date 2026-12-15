import os

ENTRY = "Sorry I'm late — a duck family chose my crosswalk for their morning parade, and honestly, they had the right of way."

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
