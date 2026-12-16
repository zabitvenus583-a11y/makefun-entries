import os

ENTRY = 'National Warm Socks Day: put on your best pair straight from the dryer, wiggle your toes, and declare today officially cozy.'

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
