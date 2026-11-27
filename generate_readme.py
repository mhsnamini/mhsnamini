import os

SECTIONS_DIR = "sections"
OUTPUT_FILE = "README.md"
ORDER = [
    "hero.md",
    "about.md",
    "project.md",
    "stack.md",
    "footer.md",
]


def generate_readme():
    parts = []
    for fname in ORDER:
        fpath = os.path.join(SECTIONS_DIR, fname)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                parts.append(f.read().strip())

    full = "\n\n".join(parts) + "\n"

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as out:
        out.write(full)
    print("OK - README.md rebuilt (black + neon green theme).")


if __name__ == "__main__":
    generate_readme()
