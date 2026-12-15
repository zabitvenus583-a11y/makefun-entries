import os

ENTRY = 'Sorry I missed the 9 AM call — the dog threw up in my shoe at 8:58, and cleaning it beat joining on camera.'

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
