import os

LINE = "Don't panic \u2014 I backed everything up first. It's on the same server. Which I just deleted."

def main():
    # Self-check gate: the entry must be non-blank, a single line, <= 140 chars.
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 140:
        raise SystemExit("entry line exceeds 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
