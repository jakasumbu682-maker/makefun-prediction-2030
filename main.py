import os
from pathlib import Path

ENTRY = 'By 2030, every fridge will have a subscription, a camera, and strong opinions about your 2 a.m. cheese.\n'

def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
