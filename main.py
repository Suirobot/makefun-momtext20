from pathlib import Path

ENTRY = "Hi honey, this is Mom. I am texting now. Please ignore the 47 photos of my thumb I sent the family chat. Love, Mom."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
