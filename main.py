import os

ENTRY = 'Clean, dedupe and sort a messy list in one spill (Google Sheets)\nFormula — paste in B2:\n=SORT(UNIQUE(FILTER(TRIM(LOWER(A2:A)),TRIM(A2:A)<>"")))\nExample:\nA (messy)       B (result)\n" Ana@X.com "   ana@x.com\nana@x.com       bob@x.com\nBOB@x.com\n(blank)\nWhen to use: any sign-up, email or name list pasted from forms, PDFs or other sheets — it replaces an hour of find-and-replace, deduping and sorting, and updates itself as new rows arrive.\nError checklist:\n- #REF! — clear the cells below B2; the result needs room to spill.\n- Duplicates survive — hidden non-breaking spaces TRIM can\'t remove; re-paste the column as plain text first.\n- Numbers become text — TRIM/LOWER return text, so skip numeric columns or wrap them in VALUE().\n- Header in the output — start the range at A2, not A1; in some locales swap commas for semicolons.'

output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
