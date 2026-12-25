#!/usr/bin/env python3
"""Lines like 'Term: definition' become Anki-ready CSV flashcards."""
import csv, sys
rows=[]
for line in open(sys.argv[1],encoding="utf-8"):
    if ":" in line:
        q,a=line.split(":",1); rows.append([f"What is {q.strip()}?",a.strip()])
with open(sys.argv[2],"w",newline="",encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
print(f"Wrote {len(rows)} flashcards to {sys.argv[2]}")
