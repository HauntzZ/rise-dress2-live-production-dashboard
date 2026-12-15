from pathlib import Path

parts = sorted(Path("source").glob("index.html.part-*"))
if not parts:
    raise SystemExit("No source parts found")
output = Path("index.html")
output.write_bytes(b"".join(part.read_bytes() for part in parts))
print(f"Rebuilt {output} from {len(parts)} parts ({output.stat().st_size:,} bytes)")
