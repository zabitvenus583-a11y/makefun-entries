import os

ENTRY = "3:07 AM: you've opened me five times. The snacks aren't respawning, but the leftover cake did ask about you."

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
