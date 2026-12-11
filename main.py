import os

entry = (
    "Your session has expired. Please log in again. "
    "Somewhere, a version of you just saved \u2014 this is not that version."
)

def main():
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert len(entry) <= 199, f"entry is {len(entry)} chars, over the 199 limit"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(entry)

    print(f"wrote {len(entry)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
