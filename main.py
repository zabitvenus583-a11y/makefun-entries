import os

LINE = (
    "BTC $46,850 next Friday: extreme fear (6) and negative funding after a "
    "5% flush to $44.7k set up a short-covering bounce to the weekly pivot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
