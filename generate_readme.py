import os
from datetime import datetime, timezone

SECTIONS_DIR = "sections"
OUTPUT_FILE = "README.md"
ORDER = [
    "hero.md",
    "about.md",
    "focus.md",
    "techstack.md",
    "projects.md",
    "whatibuild.md",
    "stats.md",
    "snake.md",
    "philosophy.md",
    "footer.md",
]


def generate_readme():
    parts = []
    for fname in ORDER:
        fpath = os.path.join(SECTIONS_DIR, fname)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                parts.append(f.read().strip())

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    full = "\n\n".join(parts)
    full += (
        "\n\n---\n\n"
        '<p align="center"><sub><code>⟳ last sync: '
        f"{stamp}</code></sub></p>\n"
    )

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as out:
        out.write(full)
    print("OK - README.md rebuilt (black + neon green theme).")


if __name__ == "__main__":
    generate_readme()
