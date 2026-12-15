import os

ENTRY = 'SAME-FACE FORMULA — fill [slots], never edit LOCK lines.\nFACE LOCK: Mara, 34, heart-shaped face, wide-set hazel eyes, straight dark brows, small upturned nose, full lower lip, mole left of chin, warm olive skin, black bob, blunt fringe.\nSTYLE+LIGHT LOCK: soft gouache, paper grain, palette teal/ochre/cream only; warm key light upper left, teal rim light right, gentle shadows, 85mm framing.\nTEMPLATE: "[FACE LOCK], [pose: arms crossed], wearing [wardrobe], in [scene], [camera: waist-up], [STYLE+LIGHT LOCK], same character, no extra people, no text."\nTHREE SCENES (only [scene]/[wardrobe] change):\n1. Yellow raincoat, rainy bus stop, holding a paper bag.\n2. Chef\'s apron, sunlit bakery, dusting flour.\n3. Red scarf, snowy rooftop at dusk, feeding pigeons.\nCHECKLIST — any "no" = regenerate: Mole left of chin? Fringe blunt, bob same length? Eye spacing/brows unchanged? Key light upper-left, teal rim right? Palette still teal/ochre/cream? Fingers correct? No text, no second face?'

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
