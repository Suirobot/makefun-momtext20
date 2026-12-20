from pathlib import Path

ENTRY = "Hi honey, this is Mom. I can text now. Ignore the 47 thumb photos in the family chat. HOW DO I UNSEND. Love, Mom."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
